# Django Sessions & Cookies

A beginner-friendly Django project that demonstrates how **Sessions** and **Cookies** work in web applications.

This project helps developers understand how Django stores user-specific data, tracks users across requests, and manages temporary browser data.

---

## Features

- Create and use Django Sessions
- Store data using Cookies
- Retrieve session and cookie data
- Delete sessions and cookies
- Understand browser-side vs server-side storage
- Beginner-friendly Django structure

---

## What Are Sessions?

Sessions allow Django to store user-specific data on the **server side** while keeping users authenticated or tracked using a unique session ID stored in the browser cookie.

### Example Use Cases
- User login systems
- Shopping carts
- Temporary user preferences
- Multi-step forms
- Authentication systems

Django stores session data securely on the server and sends only the session ID to the browser.

---

## What Are Cookies?

Cookies are small pieces of data stored directly in the user's browser.

### Example Use Cases
- Remember me functionality
- Theme preferences
- Language settings
- Tracking returning visitors

Unlike sessions, cookies store data on the client side (browser).

---

## Difference Between Sessions and Cookies

| Feature | Sessions | Cookies |
|---|---|---|
| Storage Location | Server-side | Browser-side |
| Security | More secure | Less secure |
| Size Limit | Large | Small (~4KB) |
| Sensitive Data | Recommended | Not recommended |
| Expiry | Controlled by server | Controlled by browser |

---

## Technologies Used

- Python
- Django
- HTML
- CSS

---



---

## Installation

### Clone the Repository

```bash
git clone https://github.com/abyshk-np/Django-Sessions-Cookies.git
```

### Move into Project Folder

```bash
cd Django-Sessions-Cookies
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Mac/Linux

```bash
source venv/bin/activate
```

### Install Requirements

```bash
pip install -r requirements.txt
```

### Run Server

```bash
python manage.py runserver
```

---

## Learning Outcomes

By building this project, you will understand:

- How Django sessions work internally
- How browsers store cookies
- How authentication systems maintain user state
- Difference between client-side and server-side storage
- Request and response handling in Django

---

## Real World Use Cases

### Sessions
- Login authentication
- E-commerce cart systems
- Banking applications
- Secure dashboards

### Cookies
- Dark/light mode preference
- Remembering usernames
- Website analytics
- Personalized settings

---

## Example Workflow

1. User visits website
2. Django creates a session
3. Browser stores session ID in cookie
4. User data is maintained across requests
5. Session expires after logout or timeout

This is how most modern authentication systems work.

---

## Why This Project?

This project is perfect for:
- Django beginners
- Students learning backend development
- Understanding authentication concepts
- Learning HTTP request lifecycle
- Practicing state management in web apps

---

## Contributing

Pull requests are welcome.

Feel free to fork this repository and improve it.

---

## Author

Made with Django by [Abi](https://github.com/abyshk-np)

---

## Repository

[Django-Sessions-Cookies Repository](https://github.com/abyshk-np/Django-Sessions-Cookies)



## Screenshots

![Path Page](https://github.com/abyshk-np/Django-Sessions-Cookies/blob/main/image/Screenshot%202026-05-11%20223148.png)
![Path Page](https://github.com/abyshk-np/Django-Sessions-Cookies/blob/main/image/Screenshot%202026-05-11%20223220.png)
![Path Page](https://github.com/abyshk-np/Django-Sessions-Cookies/blob/main/image/Screenshot%202026-05-11%20223301.png)
![Path Page](https://github.com/abyshk-np/Django-Sessions-Cookies/blob/main/image/Screenshot%202026-05-11%20223317.png)
![Path Page](https://github.com/abyshk-np/Django-Sessions-Cookies/blob/main/image/Screenshot%202026-05-11%20223406.png)
![Path Page](https://github.com/abyshk-np/Django-Sessions-Cookies/blob/main/image/Screenshot%202026-05-11%20223421.png)
![Path Page](https://github.com/abyshk-np/Django-Sessions-Cookies/blob/main/image/Screenshot%202026-05-11%20224230.png)
