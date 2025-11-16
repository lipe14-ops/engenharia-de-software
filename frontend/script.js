function getBaseUrl() {
    return 'http://localhost:5000';
}

function switchTab(tabName) {
    document.querySelectorAll('.tab-btn').forEach(btn => btn.classList.remove('active'));
    document.querySelectorAll('.section').forEach(section => section.classList.remove('active'));
    
    event.target.classList.add('active');
    document.getElementById(tabName).classList.add('active');
}

function displayResponse(elementId, data, isError = false) {
    const el = document.getElementById(elementId);
    el.textContent = typeof data === 'string' ? data : JSON.stringify(data, null, 2);
    el.className = 'response-area ' + (isError ? 'error' : 'success');
}

async function makeRequest(endpoint, method = 'GET', xmlContent = '', filtro = '') {
    const baseUrl = getBaseUrl();
    let url = baseUrl + endpoint;
    
    const options = {
        method: method,
    };

    if (method === 'GET') {
        if (filtro) {
            const params = new URLSearchParams();
            params.append('filtro', filtro);
            
            url += '?' + params.toString(); 
        }

    } else {
        const formData = new FormData();
        
        if (xmlContent) {
            const xmlBlob = new Blob([xmlContent], { type: 'application/xml' });
            formData.append('file', xmlBlob, 'upload.xml');
        }
        
        const filtroBlob = new Blob([filtro], { type: 'application/xml' });
        formData.append('filtro', filtroBlob, 'filtro.xml');
        
        options.body = formData;
    }

    try {
        const response = await fetch(url, options); 
        const data = await response.text();
        return { success: response.ok, data, status: response.status };
    } catch (error) {
        return { success: false, data: 'Erro: ' + error.message };
    }
}

function buildAnimalXML(identificador, especie, descricao) {
    return `<?xml version="1.0" encoding="UTF-8"?>
<animal>
    <identificador>${identificador}</identificador>
    <especie>${especie}</especie>
    <descricao>${descricao}</descricao>
</animal>`;
}

function buildRegistroXML(idAnimal, idVia, dataHora, de, para) {
    return `<?xml version="1.0" encoding="UTF-8"?>
<registro>
    <identificadorAnimal>${idAnimal}</identificadorAnimal>
    <identificadorViaAcesso>${idVia}</identificadorViaAcesso>
    <dataHora>${dataHora}:00</dataHora>
    <troca>
        <de>${de}</de>
        <para>${para}</para>
    </troca>
</registro>`;
}

function buildViaXML(identificador, estado, ambiente1, ambiente2, animaisAutorizados) {
    let animaisXML = '';
    if (animaisAutorizados && animaisAutorizados.trim()) {
        const animais = animaisAutorizados.split(',').map(a => a.trim()).filter(a => a);
        animaisXML = animais.map(id => `        <identificadorAnimalAutorizado>${id}</identificadorAnimalAutorizado>`).join('\n');
    }
    
    return `<?xml version="1.0" encoding="UTF-8"?>
<viaAcesso>
    <identificador>${identificador}</identificador>
    <estado>${estado}</estado>
    <animaisAutorizados>
${animaisXML}
    </animaisAutorizados>
    <ambientes>
        <ambiente>${ambiente1}</ambiente>
        <ambiente>${ambiente2}</ambiente>
    </ambientes>
</viaAcesso>`;
}

async function listarAnimais() {
    const xpathInput = document.getElementById('filtro-listar-animais').value.trim();
    const xpath = xpathInput || '//animal';
    const filtro = `<?xml version="1.0" encoding="UTF-8"?>
<filtro>
    <xpath>${xpath}</xpath>
</filtro>`;
    const result = await makeRequest('/animal/', 'GET', '', filtro);
    
    if (!result.success) {
        displayResponse('response-listar-animais', result.data, true);
        return;
    }

    try {
        const parser = new DOMParser();
        const xmlDoc = parser.parseFromString(result.data, 'text/xml');

        const parserError = xmlDoc.querySelector('parsererror');
        if (parserError) {
            console.error("Erro de Parse XML:", parserError.textContent);
            throw new Error('O servidor retornou um XML inválido.');
        }

        const animais = xmlDoc.getElementsByTagName('animal');
        
        if (animais.length === 0) {
            document.getElementById('response-listar-animais').innerHTML = '<div class="empty-state">Nenhum animal encontrado</div>';
            document.getElementById('response-listar-animais').className = 'response-area';
            return;
        }

        let cardsHTML = '<div class="cards-container">';
        
        for (let animal of animais) {
            const identificador = animal.getElementsByTagName('identificador')[0]?.textContent  || 'N/A';
            const especie = animal.getElementsByTagName('especie')[0]?.textContent  || 'N/A';
            const descricao = animal.getElementsByTagName('descricao')[0]?.textContent || 'N/A';
            
            cardsHTML += `
                <div class="card">
                    <div class="card-title">${identificador}</div>
                    <div class="card-field">
                        <span class="card-field-label">Espécie:</span>
                        <span class="card-field-value">${especie}</span>
                    </div>
                    <div class="card-field">
                        <span class="card-field-label">Descrição:</span>
                        <span class="card-field-value">${descricao}</span>
                    </div>
                </div>
            `;
        }
        
        cardsHTML += '</div>';
        document.getElementById('response-listar-animais').innerHTML = cardsHTML;
        document.getElementById('response-listar-animais').className = 'response-area';
    } catch (error) {
        displayResponse('response-listar-animais', 'Erro ao processar XML: ' + error.message, true);
    }
}

async function adicionarAnimal() {
    const identificador = document.getElementById('animal-identificador').value;
    const especie = document.getElementById('animal-especie').value;
    const descricao = document.getElementById('animal-descricao').value;

    if (!identificador || !especie || !descricao) {
        displayResponse('response-adicionar-animal', 'Por favor, preencha todos os campos', true);
        return;
    }

    const xml = buildAnimalXML(identificador, especie, descricao);
    const result = await makeRequest('/animal/', 'POST', xml);
    displayResponse('response-adicionar-animal', result.data, !result.success);

    if (result.success) {
        document.getElementById('animal-identificador').value = '';
        document.getElementById('animal-especie').value = '';
        document.getElementById('animal-descricao').value = '';
    }
}

async function listarRegistros() {
    const xpathInput = document.getElementById('filtro-listar-registros').value.trim();
    const xpath = xpathInput || '//registro';
    const filtro = `<?xml version="1.0" encoding="UTF-8"?>
<filtro>
    <xpath>${xpath}</xpath>
</filtro>`;
    const result = await makeRequest('/registro/', 'GET', '', filtro);
    
    if (!result.success) {
        displayResponse('response-listar-registros', result.data, true);
        return;
    }

    try {
        const parser = new DOMParser();
        const xmlDoc = parser.parseFromString(result.data, 'text/xml');
        const registros = xmlDoc.getElementsByTagName('registro');
        
        if (registros.length === 0) {
            document.getElementById('response-listar-registros').innerHTML = '<div class="empty-state">Nenhum registro encontrado</div>';
            document.getElementById('response-listar-registros').className = 'response-area';
            return;
        }

        let cardsHTML = '<div class="cards-container">';
        
        for (let registro of registros) {
            const idAnimal = registro.getElementsByTagName('identificadorAnimal')[0]?.textContent || 'N/A';
            const idVia = registro.getElementsByTagName('identificadorViaAcesso')[0]?.textContent || 'N/A';
            const dataHora = registro.getElementsByTagName('dataHora')[0]?.textContent || 'N/A';
            const de = registro.getElementsByTagName('de')[0]?.textContent || 'N/A';
            const para = registro.getElementsByTagName('para')[0]?.textContent || 'N/A';
            
            cardsHTML += `
                <div class="card">
                    <div class="card-title">Registro - ${idAnimal}</div>
                    <div class="card-field">
                        <span class="card-field-label">Via:</span>
                        <span class="card-field-value">${idVia}</span>
                    </div>
                    <div class="card-field">
                        <span class="card-field-label">Data/Hora:</span>
                        <span class="card-field-value">${dataHora}</span>
                    </div>
                    <div class="card-field">
                        <span class="card-field-label">De:</span>
                        <span class="card-field-value">${de}</span>
                    </div>
                    <div class="card-field">
                        <span class="card-field-label">Para:</span>
                        <span class="card-field-value">${para}</span>
                    </div>
                </div>
            `;
        }
        
        cardsHTML += '</div>';
        document.getElementById('response-listar-registros').innerHTML = cardsHTML;
        document.getElementById('response-listar-registros').className = 'response-area';
    } catch (error) {
        displayResponse('response-listar-registros', 'Erro ao processar XML: ' + error.message, true);
    }
}

async function adicionarRegistro() {
    const idAnimal = document.getElementById('registro-animal').value;
    const idVia = document.getElementById('registro-via').value;
    const dataHora = document.getElementById('registro-dataHora').value;
    const de = document.getElementById('registro-de').value;
    const para = document.getElementById('registro-para').value;

    if (!idAnimal || !idVia || !dataHora || !de || !para) {
        displayResponse('response-adicionar-registro', 'Por favor, preencha todos os campos', true);
        return;
    }

    const xml = buildRegistroXML(idAnimal, idVia, dataHora, de, para);
    const result = await makeRequest('/registro/', 'POST', xml);
    displayResponse('response-adicionar-registro', result.data, !result.success);

    if (result.success) {
        document.getElementById('registro-animal').value = '';
        document.getElementById('registro-via').value = '';
        document.getElementById('registro-dataHora').value = '';
        document.getElementById('registro-de').value = '';
        document.getElementById('registro-para').value = '';
    }
}

async function verLocalizacao() {
    const filtro = `
<filtro>
    <xpath>//registro</xpath>
</filtro>`;
    const result = await makeRequest('/registro/localization', 'GET', '', filtro);

    if (!result.success) {
        displayResponse('response-localizacao', result.data, true);
        return;
    }

    try {
        const parser = new DOMParser();
        const xmlDoc = parser.parseFromString(result.data, 'text/xml');
        
        const registros = xmlDoc.getElementsByTagName('registro'); 
        
        if (registros.length === 0) {
            document.getElementById('response-localizacao').innerHTML = '<div class="empty-state">Nenhuma localização encontrada</div>';
            document.getElementById('response-localizacao').className = 'response-area';
            return;
        }

        const registrosArray = Array.from(registros);

        registrosArray.sort((a, b) => {
            const dataHoraA = a.getElementsByTagName('dataHora')[0]?.textContent || '0';
            const dataHoraB = b.getElementsByTagName('dataHora')[0]?.textContent || '0';
            
            return dataHoraB.localeCompare(dataHoraA); 
        });

        let cardsHTML = '<div class="cards-container">';
        
        for (let registro of registrosArray) {
            const idAnimal = registro.getElementsByTagName('identificadorAnimal')[0]?.textContent || 'N/A';
            const dataHora = registro.getElementsByTagName('dataHora')[0]?.textContent || 'N/A';
            const de = registro.getElementsByTagName('de')[0]?.textContent || 'N/A';
            const para = registro.getElementsByTagName('para')[0]?.textContent || 'N/A';
            
            cardsHTML += `
                <div class="card">
                    <div class="card-title">Animal: ${idAnimal}</div>
                    <div class="card-field">
                        <span class="card-field-label">Localização Atual:</span>
                        <span class="card-field-value">${para}</span>
                    </div>
                    <div class="card-field">
                        <span class="card-field-label">Data/Hora:</span>
                        <span class="card-field-value">${dataHora}</span>
                    </div>
                    <div class="card-field">
                        <span class="card-field-label">Veio de:</span>
                        <span class="card-field-value">${de}</span>
                    </div>
                </div>
            `;
        }
        
        cardsHTML += '</div>';
        document.getElementById('response-localizacao').innerHTML = cardsHTML;
        document.getElementById('response-localizacao').className = 'response-area';
        
    } catch (error) {
        displayResponse('response-localizacao', 'Erro ao processar XML: ' + error.message, true);
    }
}

async function verificarTransicoes() {
    const filtro = `
<filtro>
    <xpath>//registro</xpath>
</filtro>`;
    const result = await makeRequest('/registro/check_transition', 'GET', '', filtro);

    if (!result.success) {
        displayResponse('response-transicoes', result.data, true);
        return;
    }

    try {
        const parser = new DOMParser();
        const xmlDoc = parser.parseFromString(result.data, 'text/xml');
        
        const animais = xmlDoc.getElementsByTagName('animal');
        
        if (animais.length === 0) {
            document.getElementById('response-transicoes').innerHTML = '<div class="empty-state">Nenhuma transição verificada</div>';
            document.getElementById('response-transicoes').className = 'response-area';
            return;
        }

        let cardsHTML = '<div class="cards-container">';
        
        for (let animal of animais) {
            const idAnimal = animal.getAttribute('id') || 'N/A';
            const alerta = animal.getElementsByTagName('alerta')[0];
            
            let tipo = 'info'; 
            let mensagem = 'Sem informações';

            if (alerta) {
                tipo = alerta.getAttribute('tipo') || 'info';
                mensagem = alerta.textContent || 'Sem mensagem';
            }
            
            cardsHTML += `
                <div class="card">
                    <div class="card-title">
                        Animal: ${idAnimal}
                        <span class="card-badge ${tipo}">${tipo}</span>
                    </div>
                    <div class="card-field">
                        <span class="card-field-value">${mensagem}</span>
                    </div>
                </div>
            `;
        }
        
        cardsHTML += '</div>';
        document.getElementById('response-transicoes').innerHTML = cardsHTML;
        document.getElementById('response-transicoes').className = 'response-area';
        
    } catch (error) {
        displayResponse('response-transicoes', 'Erro ao processar XML: ' + error.message, true);
    }
}

async function verResumo() {
    const day = document.getElementById('summaryDay').value.trim(); 
    
    if (!day) {
        displayResponse('response-resumo', 'Por favor, selecione uma data', true);
        return;
    }
    const filtro = `
    <filtro>
    <xpath>//registro</xpath>
</filtro>
`;
    const result = await makeRequest('/registro/summary/' + day, 'GET', '', filtro);
    console.log(result.data)

    if (!result.success) {
        displayResponse('response-resumo', result.data, true);
        return;
    }

    try {
        const parser = new DOMParser();
        const xmlDoc = parser.parseFromString(result.data, 'text/xml');
        
        const resumoRoot = xmlDoc.getElementsByTagName('resumoDia')[0];
        
        if (!resumoRoot) {
            const erro = xmlDoc.querySelector('parsererror');
            if (erro) {
                throw new Error('Erro ao processar XML: ' + erro.textContent);
            }
            document.getElementById('response-resumo').innerHTML = '<div class="empty-state">Nenhum resumo encontrado.</div>';
            document.getElementById('response-resumo').className = 'response-area';
            return;
        }

        let cardsHTML = ''; 

        const qtdPorViaEl = resumoRoot.getElementsByTagName('quantidadePorVia')[0];
        const areas = qtdPorViaEl ? qtdPorViaEl.getElementsByTagName('area') : [];

        cardsHTML += '<div class="card summary-card">'; 
        cardsHTML += '<div class="card-title">Saldo de Animais por Área</div>';
        
        if (areas.length === 0) {
            cardsHTML += '<div class="card-field-value">Nenhum saldo a reportar.</div>';
        } else {
            for (let area of areas) {
                const nome = area.getAttribute('nome');
                const count = area.textContent;
                cardsHTML += `
                    <div class="card-field">
                        <span class="card-field-label">${nome}:</span>
                        <span class="card-field-value">${count}</span>
                    </div>
                `;
            }
        }
        cardsHTML += '</div>'; 

        const animaisPorViaEl = resumoRoot.getElementsByTagName('animaisPorVia')[0];
        const vias = animaisPorViaEl ? animaisPorViaEl.getElementsByTagName('via') : [];

        cardsHTML += '<div class="cards-container">'; 

        if (vias.length === 0) {
             cardsHTML += '<div class="empty-state">Nenhum registro de animal por via.</div>';
        } else {
            for (let via of vias) {
                const viaNome = via.getAttribute('nome');
                cardsHTML += `
                    <div class="card">
                        <div class="card-title">Via: ${viaNome}</div>
                `;

                const registros = via.getElementsByTagName('registro');
                if (registros.length === 0) {
                    cardsHTML += '<div class="card-field-value">Nenhum registro nesta via.</div>';
                } else {
                    for (let registro of registros) {
                        const idAnimal = registro.getElementsByTagName('identificadorAnimal')[0]?.textContent || 'N/A';
                        const dataHora = registro.getElementsByTagName('dataHora')[0]?.textContent || 'N/A';
                        const de = registro.getElementsByTagName('de')[0]?.textContent || 'N/A';
                        const para = registro.getElementsByTagName('para')[0]?.textContent || 'N/A';

                        cardsHTML += `
                            <div class="card-field-group">
                                <div class="card-field">
                                    <span class="card-field-label">Animal:</span>
                                    <span class="card-field-value">${idAnimal}</span>
                                </div>
                                <div class="card-field">
                                    <span class="card-field-label">Hora:</span>
                                    <span class="card-field-value">${dataHora}</span>
                                </div>
                                <div class="card-field">
                                    <span class="card-field-label">De:</span>
                                    <span class="card-field-value">${de}</span>
                                </div>
                                <div class="card-field">
                                    <span class="card-field-label">Para:</span>
                                    <span class="card-field-value">${para}</span>
                                </div>
                            </div>
                        `;
                    }
                }
                cardsHTML += '</div>'; 
            }
        }
        cardsHTML += '</div>'; 

        document.getElementById('response-resumo').innerHTML = cardsHTML;
        document.getElementById('response-resumo').className = 'response-area';

    } catch (error) {
        displayResponse('response-resumo', 'Erro ao processar XML: ' + error.message, true);
    }
}

async function listarVias() {
    const xpathInput = document.getElementById('filtro-listar-vias').value.trim();
    const xpath = xpathInput || '//viaAcesso';
    const filtro = `
<filtro>
    <xpath>${xpath}</xpath>
</filtro>`;
    const result = await makeRequest('/viadeacesso/', 'GET', '', filtro);
    
    if (!result.success) {
        displayResponse('response-listar-vias', result.data, true);
        return;
    }

    try {
        const parser = new DOMParser();
        const xmlDoc = parser.parseFromString(result.data, 'text/xml');
        const vias = xmlDoc.getElementsByTagName('viaAcesso');
        
        if (vias.length === 0) {
            document.getElementById('response-listar-vias').innerHTML = '<div class="empty-state">Nenhuma via de acesso encontrada</div>';
            document.getElementById('response-listar-vias').className = 'response-area';
            return;
        }

        let cardsHTML = '<div class="cards-container">';
        
        for (let via of vias) {
            const identificador = via.getElementsByTagName('identificador')[0]?.textContent || 'N/A';
            const estado = via.getElementsByTagName('estado')[0]?.textContent || 'N/A';
            const ambientes = via.getElementsByTagName('ambiente');
            const ambiente1 = ambientes[0]?.textContent || 'N/A';
            const ambiente2 = ambientes[1]?.textContent || 'N/A';
            
            const animaisAutorizados = via.getElementsByTagName('identificadorAnimalAutorizado');
            let animaisList = [];
            for (let animal of animaisAutorizados) {
                animaisList.push(animal.textContent);
            }
            const animaisText = animaisList.length > 0 ? animaisList.join(', ') : 'Nenhum';
            
            cardsHTML += `
                <div class="card">
                    <div class="card-title">${identificador} <span class="card-badge ${estado}">${estado}</span></div>
                    <div class="card-field">
                        <span class="card-field-label">Ambiente 1:</span>
                        <span class="card-field-value">${ambiente1}</span>
                    </div>
                    <div class="card-field">
                        <span class="card-field-label">Ambiente 2:</span>
                        <span class="card-field-value">${ambiente2}</span>
                    </div>
                    <div class="card-field">
                        <span class="card-field-label">Autorizados:</span>
                        <span class="card-field-value">${animaisText}</span>
                    </div>
                </div>
            `;
        }
        
        cardsHTML += '</div>';
        document.getElementById('response-listar-vias').innerHTML = cardsHTML;
        document.getElementById('response-listar-vias').className = 'response-area';
    } catch (error) {
        displayResponse('response-listar-vias', 'Erro ao processar XML: ' + error.message, true);
    }
}

async function adicionarVia() {
    const identificador = document.getElementById('via-identificador').value;
    const estado = document.getElementById('via-estado').value;
    const ambiente1 = document.getElementById('via-ambiente1').value;
    const ambiente2 = document.getElementById('via-ambiente2').value;
    const animais = document.getElementById('via-animais').value;

    if (!identificador || !ambiente1 || !ambiente2) {
        displayResponse('response-adicionar-via', 'Por favor, preencha os campos obrigatórios', true);
        return;
    }

    const xml = buildViaXML(identificador, estado, ambiente1, ambiente2, animais);
    const result = await makeRequest('/viadeacesso/', 'POST', xml);
    displayResponse('response-adicionar-via', result.data, !result.success);

    if (result.success) {
        document.getElementById('via-identificador').value = '';
        document.getElementById('via-estado').value = 'aberto';
        document.getElementById('via-ambiente1').value = '';
        document.getElementById('via-ambiente2').value = '';
        document.getElementById('via-animais').value = '';
    }
}

document.getElementById('summaryDay').valueAsDate = new Date();