# 🚀 Guía de Despliegue

Esta guía te lleva paso a paso desde el código en tu máquina hasta el sitio corriendo en Internet.

---

## 📦 Parte 1 — Subir a GitHub

### 1.1. Crear cuenta y repositorio

1. Si aún no tienes cuenta, créala en https://github.com/signup
2. Inicia sesión y haz clic en el botón verde **"New"** (o ve a https://github.com/new)
3. Configura el repositorio:
   - **Repository name:** `tem742-act02-laura-lopez`
   - **Description:** `Actividad N° 02 — AndesCode Summit 2026 | Flask + Jinja2 + Tailwind`
   - **Visibility:** ✅ **Public** (para que Render pueda leerlo gratis)
   - ❌ **NO marques** "Add a README file"
   - ❌ **NO marques** "Add .gitignore"
   - ❌ **NO marques** "Choose a license"
4. Haz clic en **"Create repository"**

### 1.2. Subir el código desde tu computadora

Abre una terminal **dentro de la carpeta del proyecto** y ejecuta estos comandos en orden:

```bash
# 1. Inicializar git (solo la primera vez)
git init

# 2. Configurar tu identidad (reemplaza con tus datos reales si aún no lo hiciste)
git config user.name "Jhon Kevin Laura Lopez"
git config user.email "elasesinodedota@gmail.com"

# 3. Agregar todos los archivos
git add .

# 4. Primer commit
git commit -m "feat: AndesCode Summit 2026 - aplicación Flask inicial"

# 5. Cambiar rama a main
git branch -M main

# 6. Conectar con GitHub (reemplaza la URL con la de tu repo)
git remote add origin https://github.com/CoDe-PhAmToM/tem742-act02-laura-lopez.git

# 7. Subir
git push -u origin main
```

> Si te pide credenciales, GitHub ya **no acepta contraseña**. Debes usar un **Personal Access Token (PAT)**:
> 1. Ve a https://github.com/settings/tokens
> 2. **Generate new token (classic)** → marca scope `repo` → genera
> 3. Copia el token y úsalo como contraseña en el `git push`.

### 1.3. Verificar

Recarga tu repositorio en GitHub. Deberías ver todos los archivos subidos. ✅

---

## ☁️ Parte 2 — Desplegar en Render.com

Render.com tiene un plan gratuito perfecto para este proyecto.

### 2.1. Crear cuenta

1. Ve a https://render.com/
2. **Get Started** → **Sign up with GitHub** (la forma más rápida)
3. Autoriza a Render a leer tus repositorios

### 2.2. Crear el Web Service

1. En el dashboard, clic en **"+ New"** → **"Web Service"**
2. **"Connect a repository"** → busca `tem742-act02-laura-lopez` → **Connect**

### 2.3. Configuración del servicio

Llena el formulario con exactamente estos valores:

| Campo | Valor |
|---|---|
| **Name** | `andescode-summit-2026` |
| **Region** | `Oregon (US West)` (o la más cercana) |
| **Branch** | `main` |
| **Root Directory** | *(dejar vacío)* |
| **Runtime** | `Python 3` |
| **Build Command** | `pip install -r requirements.txt` |
| **Start Command** | `gunicorn app:app` |
| **Instance Type** | `Free` |

### 2.4. Variables de entorno

Clic en **"Advanced"** → **"Add Environment Variable"**:

| Key | Value |
|---|---|
| `SECRET_KEY` | `un-texto-largo-aleatorio-minimo-32-caracteres-abc123xyz789` |
| `PYTHON_VERSION` | `3.11.9` |

> Tip para el `SECRET_KEY`: genera uno ejecutando `python -c "import secrets; print(secrets.token_hex(32))"`

### 2.5. Deploy

1. Clic en **"Create Web Service"** (botón grande abajo).
2. Render empezará el build. Verás logs en vivo.
3. Espera 2-4 minutos hasta que aparezca:
   ```
   ==> Your service is live 🎉
   ```
4. La URL de tu sitio estará arriba del dashboard. Algo como:
   ```
   https://andescode-summit-2026.onrender.com
   ```

### 2.6. Verificar funcionamiento

Abre la URL y prueba:
- ✅ Landing carga con gradientes
- ✅ Navegación funciona (Inicio, Agenda, Ponentes)
- ✅ Formulario envía y redirige a `/gracias`
- ✅ Ruta inexistente muestra el 404

---

## 🔄 Actualizar el sitio en el futuro

Render se re-despliega automáticamente en cada `git push`:

```bash
# Haz cambios en tu código...
git add .
git commit -m "fix: corrección menor en header"
git push
```

En ~2 minutos Render tendrá la nueva versión en vivo.

---

## ⚠️ Notas importantes del plan gratuito de Render

- El servicio **"duerme" tras 15 min sin tráfico**. La primera petición tras despertar tarda ~50 segundos.
- Tienes **750 horas/mes** de uptime. Es suficiente para un proyecto académico.
- El **archivo `data/inscritos.json` NO persiste entre deploys** (el filesystem es efímero). Para producción real usarías una base de datos como PostgreSQL (Render la ofrece gratis por 90 días).

---

## 🆘 Problemas comunes

| Problema | Solución |
|---|---|
| `ModuleNotFoundError: flask` en Render | Revisa que `requirements.txt` esté en la raíz y tenga `Flask==3.0.3` |
| El CSS no carga (página sin estilos) | Verifica que `static/css/output.css` esté en el repo. Ejecuta `npm run build:css` y haz push de nuevo |
| `Internal Server Error` | Mira los logs en Render → pestaña "Logs" |
| El formulario da 404 | Asegúrate de que `Start Command` sea exactamente `gunicorn app:app` |

---

## ✅ Checklist de entrega

- [ ] Código subido a GitHub (repo público)
- [ ] README completo visible en GitHub
- [ ] Servicio desplegado y corriendo en Render
- [ ] URL de Render funcionando
- [ ] Formulario probado end-to-end en producción
- [ ] PDF de entrega con capturas generado
- [ ] Entregables enviados al docente antes del **20 de abril de 2026 · 23:55**
