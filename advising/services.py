from students.models import Student
from curriculum.models import Course
from planning.models import SemesterOffering

def evaluate_student_load(rut, period='202610'):
    student = Student.objects.get(rut=rut)

    approved_codes = set(
        student.capp_records.filter(status__icontains='aprob')
        .values_list('course_code', flat=True)
    )

    courses = Course.objects.all().order_by('level', 'code')
    offerings = SemesterOffering.objects.filter(period=period)
    offered_codes = set(offerings.values_list('course__code', flat=True))

    result = []

    for course in courses:
        prereq_codes = set(
            course.prerequisites.values_list('required_course__code', flat=True)
        )
        missing_prereqs = prereq_codes - approved_codes

        approved = course.code in approved_codes
        offered = course.code in offered_codes
        lower_level_pending = course.level < student.current_level and not approved

        if approved:
            status = 'APROBADO'
        elif missing_prereqs:
            status = 'NO_PUEDE_TOMAR'
        elif not offered:
            status = 'NO_OFERTADO'
        else:
            status = 'PUEDE_TOMAR'

        priority = 'ALTA' if lower_level_pending and status == 'PUEDE_TOMAR' else 'NORMAL'

        result.append({
            'course': course,
            'status': status,
            'priority': priority,
            'missing_prereqs': list(missing_prereqs),
            'offered': offered,
            'approved': approved,
            'lower_level_pending': lower_level_pending,
        })

    return {
        'student': student,
        'period': period,
        'approved_codes': approved_codes,
        'courses': result,
    }
