from rest_framework import serializers
from .models import (
    Department,
    BdLine,
    BdMachine,
    SparePart,
    SubEquipment,
    BreakdownSlip
)


class DepartmentSerializer(serializers.ModelSerializer):
    """serialize Department Model."""

    class Meta:
        """Metadata for Departmentserializer class."""

        model = Department
        fields = ('id', 'name', )


class BdLineSerializer(serializers.ModelSerializer):
    """serialize Department Model."""

    machines = serializers.StringRelatedField(many=True)

    class Meta:
        """Metadata for Departmentserializer class."""

        model = BdLine
        fields = ('id', 'name', 'machines', )


class BdMachineSerializer(serializers.ModelSerializer):
    """serialize Department Model."""

    sub_equips = serializers.StringRelatedField(many=True)
    line_id = serializers.StringRelatedField()

    class Meta:
        """Metadata for Departmentserializer class."""

        model = BdMachine
        fields = ('id', 'name', 'line_id', 'sub_equips')


class SparePartSerializer(serializers.ModelSerializer):
    """serialize Department Model."""

    class Meta:
        """Metadata for Departmentserializer class."""

        model = SparePart
        fields = ('id', 'item_code', 'name', 'cost', 'full_name')


class SubEquipmentSerializer(serializers.ModelSerializer):
    """serialize SubEquipment Model."""

    parent = serializers.StringRelatedField(source='parent_id')
    machine = serializers.StringRelatedField(source='machine_id')
    childs = serializers.StringRelatedField(many=True)

    class Meta:
        """Metadata for Departmentserializer class."""

        model = SubEquipment
        fields = ('id', 'name', 'machine', 'parent', 'childs')


class BreakdownSlipSerializer(serializers.ModelSerializer):
    """serialize Department Model."""

    class Meta:
        """Metadata for Departmentserializer class."""

        model = BreakdownSlip
        fields = (
            'id', 'slip_number', 'line_name', 'machine_name', 'shift',
            'start_date', 'end_date', 'received_date', 'total_time',
            'operator', 'maintenance_person', 'problem_description',
            'notes', 'sub_equipments', 'use_spare_part', 'required_spare_part',
            'operator_sign', 'operator_name', 'operator_dept',
            'maintenance_person_sign', 'maintenance_person_name', 'maintenance_person_dept', 
        )
