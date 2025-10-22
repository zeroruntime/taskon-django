## **TaskOn Backend**

TaskOn is a simple to-do application designed for learning full-stack development.
This repository contains the **Django backend**, which provides a RESTful API for managing tasks — including creating, updating, deleting, and retrieving to-do items.

---

### **Tech Stack**

* **Backend Framework:** Django 5+
* **API Layer:** Django REST Framework (DRF)
* **Database:** SQLite (default) — easily switchable to PostgreSQL or MySQL
* **Frontend:** [Angular App (TaskOn Frontend)](https://github.com/zeroruntime/taskon-angular)

---

### **Features**

* Create, read, update, and delete (CRUD) tasks
* RESTful API endpoints with JSON responses
* Simple, modular structure for learning Django best practices
* Cross-origin support for integration with the Angular frontend
* Easy setup for local development

---

### **API Overview**

| Method   | Endpoint           | Description              |
| -------- | ------------------ | ------------------------ |
| `GET`    | `/api/tasks/`      | List all tasks           |
| `POST`   | `/api/tasks/`      | Create a new task        |
| `GET`    | `/api/tasks/<id>/` | Retrieve a specific task |
| `PATCH`  | `/api/tasks/<id>/toggle` | Partially update a task  |
| `DELETE` | `/api/tasks/<id>/` | Delete a task            |

Example `PATCH` request:

```bash
curl -X PATCH http://127.0.0.1:8000/api/tasks/1/ \
     -H "Content-Type: application/json" \
     -d '{"completed": true}'
```

---

### **Setup Instructions**

1. **Clone the repository**

   ```bash
   git clone https://github.com/zeroruntime/taskon-backend.git
   cd taskon-django
   ```

2. **Create a virtual environment**

   ```bash
   python -m venv venv
   source venv/bin/activate      # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**

   ```bash
   python manage.py migrate
   ```

5. **Start the development server**

   ```bash
   python manage.py runserver
   ```

6. **API available at:**

   ```
   http://127.0.0.1:8000/tasks/
   ```

---

### **Learning Goals**

* Understand how Django and DRF work together to build APIs
* Practice connecting a REST API to a modern frontend (Angular)
* Learn about CRUD operations, serializers, and API endpoints
* Get comfortable with local development and API testing tools

---

### **License**

This project is for educational purposes.
You’re free to modify and use it for your own learning projects.

---
