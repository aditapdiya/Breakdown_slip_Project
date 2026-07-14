from django.utils.crypto import get_random_string
import string
from restapi.models import (
    Department,
    BdLine,
    BdMachine,
    SparePart,
    SubEquipment,
    BreakdownSlip
)
import datetime


def create_breakdown_slip(form):
    """Create a new breakdown slip with data."""
    line = BdMachine.objects.get(pk=form.get('line_name'))
    machine = BdMachine.objects.get(pk=form.get('machine_name'))
    micro_categ_level_1 = SubEquipment.objects.get(pk=form.get('micro_categ_level_1')) if form.get('micro_categ_level_1') else None
    micro_categ_level_2 = SubEquipment.objects.get(pk=form.get('micro_categ_level_2')) if form.get('micro_categ_level_2') else None

    used_spare_part = SparePart.objects.get(pk=form.get('used_spare_part')) if form.get('used_spare_part') else None
    reqd_spare_part = SparePart.objects.get(pk=form.get('reqd_spare_part')) if form.get('reqd_spare_part') else None

    operator_dept = Department.objects.get(pk=form.get('operator_dept')) if form.get('operator_dept') else None
    maintenance_dept = Department.objects.get(pk=form.get('maintenance_dept')) if form.get('maintenance_dept') else None

    start_date = datetime.datetime.strptime(form.get('start_date'), '%d %b %Y %I:%M %p')
    end_date = datetime.datetime.strptime(form.get('end_date'), '%d %b %Y %I:%M %p')
    received_date = datetime.datetime.strptime(form.get('received_date'), '%d %b %Y %I:%M %p')
    total_time = form.get('total_time')

    slip_number = get_new_slip_number()
    bdslip = BreakdownSlip(
        slip_number=slip_number,
        line_name=line.name if line else None,
        machine_name=machine.name if machine else None,
        shift=form.get('shift'),
        start_date=start_date,
        end_date=end_date,
        received_date=received_date,
        total_time=total_time,
        problem_description=form.get('problem_description'),
        notes=form.get('notes'),
        sub_equipments=[
            micro_categ_level_1.name if micro_categ_level_1 else "",
            micro_categ_level_2.name if micro_categ_level_2 else "",
        ],
        used_spare_part=used_spare_part,
        required_spare_part=reqd_spare_part,
        operator_emp_code=form.get('operator_emp_code'),
        operator_name=form.get('operator_name'),
        operator_dept=operator_dept,
        maintenance_emp_code=form.get('maintenance_emp_code'),
        maintenance_name=form.get('maintenance_name'),
        maintenance_dept=maintenance_dept,
    )
    bdslip.save()
    return bdslip.slip_number


def get_new_slip_number():
    """Slip."""
    run_loop = True
    slip_number = None
    while run_loop:
        slip_number = get_random_string(
            length=11,
            allowed_chars=string.ascii_uppercase + string.digits
        )
        existing_bd = BreakdownSlip.objects.filter(slip_number=slip_number)
        if not existing_bd:
            run_loop = False
    return slip_number
