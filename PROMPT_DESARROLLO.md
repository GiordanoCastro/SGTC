# Prompt para desarrollar el sistema en Python + Django

Actúa como un desarrollador senior experto en Python, Django, pandas, diseño de bases de datos y sistemas académicos universitarios. Necesito construir un sistema web de apoyo a la toma de carga académica para estudiantes de Ingeniería Civil Informática.

## Objetivo del sistema

Crear una aplicación Django que permita ingresar el RUT de un estudiante y generar una recomendación de carga académica, mostrando una malla curricular visual con los ramos que el estudiante:

- ya tiene aprobados;
- puede tomar;
- no puede tomar por prerrequisitos pendientes;
- no puede tomar porque no está ofertado;
- debería priorizar porque pertenece a niveles inferiores;
- podría tomar, pero presenta tope horario.

## Archivos institucionales de entrada

El sistema debe utilizar como insumo los siguientes archivos:

1. Reporte de matrícula total en Excel:
   - RUT del estudiante.
   - Nombre.
   - Carrera.
   - Nivel.
   - Cohorte.
   - Estado académico.

2. Ficha CAPP individual del estudiante en CSV:
   - Asignaturas aprobadas.
   - Asignaturas pendientes.
   - Códigos de asignatura.
   - Créditos.
   - Estado de avance curricular.

3. Plan de estudios en Excel:
   - Código de asignatura.
   - Nombre de asignatura.
   - Nivel.
   - Créditos.
   - Prerrequisitos.
   - Área formativa.

4. Planificación general y detallada del semestre:
   - Asignaturas ofertadas.
   - Sección.
   - NRC.
   - Docente.
   - Modalidad.
   - Cupos.

5. Horario del semestre:
   - NRC.
   - Código de asignatura.
   - Sección.
   - Día.
   - Hora inicio.
   - Hora término.
   - Sala.

## Reglas de negocio

1. Al ingresar el RUT, buscar al estudiante en el reporte de matrícula.
2. Asociar la ficha CAPP cargada al estudiante.
3. Determinar los cursos aprobados.
4. Cruzar los cursos aprobados con el plan de estudios.
5. Para cada asignatura pendiente:
   - verificar si cumple prerrequisitos;
   - verificar si está ofertada en la planificación semestral;
   - verificar si tiene horario disponible;
   - identificar posibles topes horarios;
   - marcar prioridad alta si pertenece a un nivel inferior al nivel actual del estudiante.
6. El sistema debe recomendar primero los ramos pendientes de niveles inferiores.
7. La visualización debe parecerse a una malla académica, organizada por niveles.
8. Cada asignatura debe mostrarse con un estado:
   - APROBADO;
   - PUEDE_TOMAR;
   - NO_PUEDE_TOMAR;
   - NO_OFERTADO;
   - TOPE_HORARIO;
   - PRIORIDAD_ALTA.

## Requerimientos técnicos

Desarrollar el sistema en Django con las siguientes aplicaciones:

- students
- curriculum
- planning
- advising

Crear modelos para:

- Student
- CappRecord
- Course
- Prerequisite
- SemesterOffering
- ScheduleBlock

Crear servicios para:

- importar matrícula;
- importar CAPP;
- importar plan de estudios;
- importar planificación;
- importar horario;
- evaluar carga académica;
- detectar prerrequisitos pendientes;
- detectar asignaturas ofertadas;
- detectar topes horarios;
- calcular créditos disponibles y pendientes por nivel.

Crear vistas para:

- cargar archivos institucionales;
- consultar estudiante por RUT;
- visualizar datos del estudiante;
- visualizar malla académica;
- visualizar propuesta de carga académica.

## Resultado esperado

Entregar:

1. Código Django completo.
2. Modelos.
3. Vistas.
4. Templates.
5. Importadores usando pandas.
6. Servicio de evaluación de carga académica.
7. README con instrucciones.
8. Interfaz visual tipo malla académica.

El código debe estar organizado, documentado y preparado para que luego pueda ajustarse a los nombres reales de columnas de los archivos institucionales.
