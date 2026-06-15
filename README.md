# Sistema de Toma de Carga Académica

Sistema web desarrollado en Python + Django para apoyar la toma de carga académica de estudiantes, cruzando:

- Reporte de matrícula total.
- Ficha CAPP individual del estudiante.
- Plan de estudios.
- Planificación semestral.
- Horario del periodo académico.

## Funcionalidad principal

Al ingresar el RUT de un estudiante, el sistema debe:

1. Buscar sus datos en el reporte de matrícula.
2. Cargar o asociar su ficha CAPP.
3. Identificar asignaturas aprobadas y pendientes.
4. Cruzar la información con el plan de estudios.
5. Revisar prerrequisitos.
6. Revisar planificación semestral.
7. Revisar horarios disponibles.
8. Mostrar una malla académica visual indicando:
   - Ramos aprobados.
   - Ramos que puede tomar.
   - Ramos que no puede tomar.
   - Ramos no ofertados.
   - Ramos con posible tope horario.
   - Ramos prioritarios de niveles inferiores.

## Instalación sugerida

```bash
python -m venv venv
venv\Scripts\activate   # Windows
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Usuario administrador

```bash
python manage.py createsuperuser
```

## Estructura general

- `students`: gestión de estudiantes y fichas CAPP.
- `curriculum`: plan de estudios, asignaturas y prerrequisitos.
- `planning`: planificación semestral y horarios.
- `advising`: lógica de cruce y recomendación de carga académica.
- `templates`: vistas HTML para la malla académica.
