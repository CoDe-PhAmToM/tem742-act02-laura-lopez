"""
AndesCode Summit 2026 — Aplicación Flask + Jinja2
Actividad N° 02 — TEM-742 Tecnologías Emergentes II
Autor: Jhon Kevin Laura Lopez — UPEA
"""
import json
import os
import re
from datetime import datetime
from flask import (
    Flask, render_template, request, redirect,
    url_for, flash, session
)

# ---------------------------------------------------------------------------
# Configuración de la aplicación
# ---------------------------------------------------------------------------
app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY", "andescode-summit-2026-secret-key-dev"
)

# Ruta al archivo JSON que guarda las inscripciones
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
INSCRITOS_FILE = os.path.join(DATA_DIR, "inscritos.json")

os.makedirs(DATA_DIR, exist_ok=True)
if not os.path.exists(INSCRITOS_FILE):
    with open(INSCRITOS_FILE, "w", encoding="utf-8") as f:
        json.dump([], f, ensure_ascii=False, indent=2)


# ---------------------------------------------------------------------------
# Datos del evento (se inyectan en todas las plantillas)
# ---------------------------------------------------------------------------
EVENTO = {
    "nombre": "AndesCode Summit 2026",
    "slogan": "Donde los Andes se encuentran con el futuro",
    "descripcion": (
        "El festival internacional de desarrolladores e innovación "
        "tecnológica más importante de la región andina. Tres días de "
        "keynotes, talleres prácticos, networking y un hackathon de cierre."
    ),
    "fecha_inicio": "12 de junio de 2026",
    "fecha_fin": "14 de junio de 2026",
    "sede": "Hotel Radisson, La Paz — Bolivia",
    "modalidad": "Presencial + Streaming global",
    "estadisticas": {
        "ponentes": 12,
        "talleres": 8,
        "dias": 3,
        "paises": 6,
    },
    "ejes": [
        {"nombre": "Inteligencia Artificial", "icono": "brain"},
        {"nombre": "Cloud & DevOps", "icono": "cloud"},
        {"nombre": "Ciberseguridad", "icono": "shield"},
        {"nombre": "Blockchain & Web3", "icono": "link"},
        {"nombre": "Realidad Extendida", "icono": "glasses"},
    ],
}

PONENTES = [
    {
        "nombre": "Dra. Valentina Rojas",
        "pais": "Chile",
        "cargo": "Head of AI — MercadoLibre",
        "tema": "IA Generativa en Producción a Gran Escala",
        "foto": "ponente1.svg",
    },
    {
        "nombre": "Carlos Mamani",
        "pais": "Bolivia",
        "cargo": "Cloud Architect — AWS",
        "tema": "Arquitecturas Serverless para Startups",
        "foto": "ponente2.svg",
    },
    {
        "nombre": "Sofía Herrera",
        "pais": "España",
        "cargo": "CTO — CyberShield",
        "tema": "Zero Trust en Entornos Híbridos",
        "foto": "ponente3.svg",
    },
    {
        "nombre": "Diego Fernández",
        "pais": "Argentina",
        "cargo": "Blockchain Lead — Binance Labs",
        "tema": "Web3 más allá de las criptomonedas",
        "foto": "ponente4.svg",
    },
    {
        "nombre": "Mei-Lin Zhang",
        "pais": "EE.UU.",
        "cargo": "XR Research — Meta Reality Labs",
        "tema": "El futuro de la computación espacial",
        "foto": "ponente5.svg",
    },
    {
        "nombre": "Dr. Luis Quispe",
        "pais": "Bolivia",
        "cargo": "Investigador IA — UPEA",
        "tema": "Procesamiento de Lenguas Originarias con NLP",
        "foto": "ponente6.svg",
    },
]

AGENDA = [
    {
        "dia": "Día 1 — Viernes 12 de junio",
        "subtitulo": "Apertura e Inteligencia Artificial",
        "sesiones": [
            {"hora": "08:30 - 09:30", "titulo": "Registro y desayuno de bienvenida", "tipo": "break"},
            {"hora": "09:30 - 10:00", "titulo": "Ceremonia de apertura", "tipo": "keynote"},
            {"hora": "10:00 - 11:00", "titulo": "Keynote: IA Generativa en Producción", "ponente": "Dra. Valentina Rojas", "tipo": "keynote"},
            {"hora": "11:15 - 12:45", "titulo": "Taller: Fine-tuning de LLMs con datos propios", "tipo": "taller"},
            {"hora": "14:00 - 15:30", "titulo": "Panel: Ética y regulación de la IA en Latinoamérica", "tipo": "panel"},
            {"hora": "16:00 - 17:30", "titulo": "Taller: RAG y bases de datos vectoriales", "tipo": "taller"},
            {"hora": "19:00 - 22:00", "titulo": "Cóctel de bienvenida y networking", "tipo": "networking"},
        ],
    },
    {
        "dia": "Día 2 — Sábado 13 de junio",
        "subtitulo": "Cloud, DevOps y Ciberseguridad",
        "sesiones": [
            {"hora": "09:00 - 10:00", "titulo": "Keynote: Arquitecturas Serverless", "ponente": "Carlos Mamani", "tipo": "keynote"},
            {"hora": "10:15 - 11:45", "titulo": "Taller: Kubernetes de cero a producción", "tipo": "taller"},
            {"hora": "12:00 - 13:00", "titulo": "Charla: Zero Trust en Entornos Híbridos", "ponente": "Sofía Herrera", "tipo": "charla"},
            {"hora": "14:30 - 16:00", "titulo": "Taller: Pentesting y Red Team moderno", "tipo": "taller"},
            {"hora": "16:15 - 17:45", "titulo": "Taller: CI/CD con GitHub Actions y Terraform", "tipo": "taller"},
            {"hora": "18:00 - 19:00", "titulo": "Feria de reclutamiento tech", "tipo": "networking"},
        ],
    },
    {
        "dia": "Día 3 — Domingo 14 de junio",
        "subtitulo": "Web3, XR y Hackathon de cierre",
        "sesiones": [
            {"hora": "09:00 - 10:00", "titulo": "Keynote: Web3 más allá de las criptomonedas", "ponente": "Diego Fernández", "tipo": "keynote"},
            {"hora": "10:15 - 11:15", "titulo": "Charla: Computación espacial y XR", "ponente": "Mei-Lin Zhang", "tipo": "charla"},
            {"hora": "11:30 - 12:30", "titulo": "Charla: NLP para lenguas originarias", "ponente": "Dr. Luis Quispe", "tipo": "charla"},
            {"hora": "13:30 - 18:00", "titulo": "Hackathon AndesCode — 4 horas intensivas", "tipo": "hackathon"},
            {"hora": "18:30 - 19:30", "titulo": "Premiación y clausura oficial", "tipo": "keynote"},
        ],
    },
]

TALLERES = [
    "Fine-tuning de LLMs con datos propios",
    "RAG y bases de datos vectoriales",
    "Kubernetes de cero a producción",
    "Pentesting y Red Team moderno",
    "CI/CD con GitHub Actions y Terraform",
    "Desarrollo de Smart Contracts en Solidity",
    "Introducción a Unity para XR",
    "Python para Data Science",
]


# ---------------------------------------------------------------------------
# Utilidades
# ---------------------------------------------------------------------------
def cargar_inscritos():
    """Lee la lista de inscritos del archivo JSON."""
    try:
        with open(INSCRITOS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def guardar_inscrito(datos):
    """Añade un nuevo inscrito al archivo JSON."""
    inscritos = cargar_inscritos()
    datos["id"] = len(inscritos) + 1
    datos["fecha_registro"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    inscritos.append(datos)
    with open(INSCRITOS_FILE, "w", encoding="utf-8") as f:
        json.dump(inscritos, f, ensure_ascii=False, indent=2)
    return datos


def validar_formulario(form):
    """
    Valida los datos del formulario de inscripción.
    Devuelve (datos_limpios, lista_de_errores).
    """
    errores = []
    datos = {
        "nombre": form.get("nombre", "").strip(),
        "apellido": form.get("apellido", "").strip(),
        "email": form.get("email", "").strip().lower(),
        "telefono": form.get("telefono", "").strip(),
        "carnet": form.get("carnet", "").strip(),
        "institucion": form.get("institucion", "").strip(),
        "tipo_participante": form.get("tipo_participante", "").strip(),
        "talla_camiseta": form.get("talla_camiseta", "").strip(),
        "modalidad": form.get("modalidad", "").strip(),
        "talleres": form.getlist("talleres"),
        "dieta": form.get("dieta", "ninguna").strip(),
        "comentarios": form.get("comentarios", "").strip(),
        "acepta_terminos": form.get("acepta_terminos") == "on",
    }

    if len(datos["nombre"]) < 2:
        errores.append("El nombre debe tener al menos 2 caracteres.")
    if len(datos["apellido"]) < 2:
        errores.append("El apellido debe tener al menos 2 caracteres.")
    if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", datos["email"]):
        errores.append("El email no tiene un formato válido.")
    if not re.match(r"^[0-9+\-\s]{7,20}$", datos["telefono"]):
        errores.append("El teléfono debe contener entre 7 y 20 dígitos.")
    if not datos["carnet"].isdigit() or len(datos["carnet"]) < 5:
        errores.append("El carnet debe contener solo dígitos (mínimo 5).")
    if len(datos["institucion"]) < 2:
        errores.append("Debe indicar su institución.")
    if datos["tipo_participante"] not in {"estudiante", "profesional", "docente", "otro"}:
        errores.append("Debe seleccionar un tipo de participante válido.")
    if datos["talla_camiseta"] not in {"XS", "S", "M", "L", "XL", "XXL"}:
        errores.append("Debe seleccionar una talla de camiseta.")
    if datos["modalidad"] not in {"presencial", "virtual"}:
        errores.append("Debe seleccionar la modalidad de participación.")
    if not datos["talleres"]:
        errores.append("Debe elegir al menos un taller de interés.")
    if not datos["acepta_terminos"]:
        errores.append("Debe aceptar los términos y condiciones.")

    return datos, errores


# ---------------------------------------------------------------------------
# Context processor: inyecta datos del evento en todas las plantillas
# ---------------------------------------------------------------------------
@app.context_processor
def inyectar_evento():
    return {
        "evento": EVENTO,
        "anio_actual": datetime.now().year,
    }


# ---------------------------------------------------------------------------
# Rutas
# ---------------------------------------------------------------------------
@app.route("/")
def index():
    """Landing principal del evento."""
    return render_template(
        "index.html",
        ponentes=PONENTES[:3],
        total_inscritos=len(cargar_inscritos()),
    )


@app.route("/agenda")
def agenda():
    """Agenda completa y lista de talleres."""
    return render_template("agenda.html", agenda=AGENDA, talleres=TALLERES)


@app.route("/ponentes")
def ponentes():
    """Listado completo de ponentes."""
    return render_template("ponentes.html", ponentes=PONENTES)


@app.route("/inscripcion", methods=["GET", "POST"])
def inscripcion():
    """Formulario de inscripción al evento."""
    if request.method == "POST":
        datos, errores = validar_formulario(request.form)

        if errores:
            for error in errores:
                flash(error, "error")
            return render_template(
                "inscripcion.html",
                talleres=TALLERES,
                datos=datos,
            )

        inscrito = guardar_inscrito(datos)
        session["ultimo_inscrito"] = inscrito
        flash("¡Inscripción registrada con éxito!", "success")
        return redirect(url_for("gracias"))

    return render_template("inscripcion.html", talleres=TALLERES, datos={})


@app.route("/gracias")
def gracias():
    """Confirmación de inscripción."""
    inscrito = session.get("ultimo_inscrito")
    if not inscrito:
        return redirect(url_for("inscripcion"))
    return render_template("gracias.html", inscrito=inscrito)


@app.errorhandler(404)
def pagina_no_encontrada(e):
    return render_template("404.html"), 404


# ---------------------------------------------------------------------------
# Entry point para desarrollo local
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_DEBUG", "1") == "1"
    app.run(host="0.0.0.0", port=port, debug=debug)
