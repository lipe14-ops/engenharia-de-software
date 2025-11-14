# 📘 APIFlask – Documentação da API  
**Versão:** 0.1.0  

---

## 🏷️ Tags

- **Animal**
- **Registro**
- **Via De Acesso**

---

# 📚 Endpoints

## 🐮 `/animal/`

### **GET** – listar animais  
Lista todos os animais cadastrados.

**Responses**
- **200** – Successful response (application/json)

---

### **POST** – adicionar animal  
Adiciona um novo animal à base de arquivos.

**Responses**
- **200** – Successful response (application/json)

---

## 📝 `/registro/`

### **GET** – listar registros  
Lista todos os registros cadastrados.

**Responses**
- **200** – Successful response (application/json)

---

### **POST** – adicionar registro  
Adiciona um novo registro à base de arquivos.

**Responses**
- **200** – Successful response (application/json)

---

## 🚪 `/viadeacesso/`

### **GET** – listar vias de acesso  
Lista todas as vias de acesso cadastradas.

**Responses**
- **200** – Successful response (application/json)

---

### **POST** – adicionar via de acesso  
Adiciona uma nova via de acesso à base de arquivos.

**Responses**
- **200** – Successful response (application/json)

---

## 📍 `/registro/localization`

### **GET** – mostrar localização  
Mostra a localização mais recente do animal.

**Responses**
- **200** – Successful response (application/json)

---

## 🔒 `/registro/check_transition`

### **GET** – mostrar a validade das transições  
Verifica se nenhum animal fugiu de seu sítio.

**Responses**
- **200** – Successful response (application/json)

---

## 📊 `/registro/summary/{day}`

### **GET** – mostrar resumo  
Mostra o resumo da movimentação que ocorreu na fazenda em determinado dia.

**Path Parameters**

| Nome | Tipo | Obrigatório | Descrição |
|------|------|-------------|------------|
| day | string | ✔ | Dia a ser consultado |

**Responses**
- **200** – Successful response (application/json)
- **404** – Not found (`HTTPError`)

---

# 🔧 Components

## 📦 Schemas

### **HTTPError**

```yaml
type: object
properties:
  detail:
    type: object
  message:
    type: string
