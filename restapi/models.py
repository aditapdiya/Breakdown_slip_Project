from django.db import models

# Create your models here.


class BaseModel(models.Model):
    """Base Model for All other models."""

    created_at = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    modified_at = models.DateTimeField(auto_now=True, blank=True, null=True)

    class Meta:
        """Meta for this Model."""

        abstract = True


class Department(BaseModel):
    """Departments."""

    name = models.CharField(
        max_length=100,
        verbose_name="Department Name",
        unique=True
    )

    class Meta:
        """Meta for this Model."""

        db_table = 'restapi_department'
        verbose_name='department'

    def __str__(self):
        """Represention name of DB model."""
        return self.name


class BdLine(BaseModel):
    """Breakdown slip Lines."""

    name = models.CharField(
        max_length=100,
        verbose_name="Line",
        unique=True
    )

    class Meta:
        """Meta for this Model."""

        db_table = 'restapi_bdline'
        verbose_name='line'

    def __str__(self):
        """Represention name of DB model."""
        return self.name


class BdMachine(BaseModel):
    """Breakdown slip Machines."""

    name = models.CharField(
        max_length=100,
        verbose_name="Machine",
    )
    line_id = models.ForeignKey(
        'BdLine',
        on_delete=models.CASCADE,
        related_name='machines',
        verbose_name="Line",
        db_column='line_id')

    class Meta:
        """Meta for this Model."""

        db_table = 'restapi_bdmachine'
        verbose_name='machine'

    def __str__(self):
        """Represention name of DB model."""
        return self.name


class SparePart(BaseModel):
    """Breakdown slip spare parts."""

    item_code = models.CharField(
        max_length=100,
        verbose_name="Item code",
        null=True
    )
    name = models.CharField(
        max_length=100,
        verbose_name="Name",
        null=True
    )
    cost = models.DecimalField(
        max_digits=20,
        decimal_places=4,
        verbose_name="Cost Price"
    )

    class Meta:
        """Meta for this Model."""

        db_table = 'restapi_sparepart'
        verbose_name='spare part'

    @property
    def full_name(self):
        """Full name of spare part."""
        if self.item_code and self.name:
            return f"{self.item_code} - {self.name}"
        elif self.name:
            return f"{self.name}"
        elif self.item_code:
            return f"{self.item_code}"

    def __str__(self):
        """Represention name of DB model."""
        if self.item_code and self.name:
            return f"{self.item_code} - {self.name}"
        elif self.name:
            return f"{self.name}"
        elif self.item_code:
            return f"{self.item_code}"



class SubEquipment(BaseModel):
    """Breakdown slip to store slip info."""

    name = models.CharField(
        max_length=100,
        verbose_name="Name"
    )
    machine_id = models.ForeignKey(
        'BdMachine',
        blank=True,
        null=True,
        on_delete=models.CASCADE,
        verbose_name="Machine",
        db_column='machine_id',
        related_name='sub_equips'
    )
    parent_id = models.ForeignKey(
        'self',
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        verbose_name="Parent",
        db_column='parent_id',
        related_name='childs'
    )

    class Meta:
        """Meta for this Model."""

        db_table = 'restapi_subequipment'
        verbose_name='sub equipment'

    def __str__(self):
        """Represention name of DB model."""
        return self.name


class BreakdownSlip(BaseModel):
    """Breakdown slip to store slip info."""

    slip_number = models.CharField(
        max_length=100,
        verbose_name="Slip Number",
        unique=True,
    )
    line_name = models.CharField(
        max_length=100,
        verbose_name="Line"
    )
    machine_name = models.CharField(
        max_length=100,
        verbose_name="Machine"
    )
    shift = models.CharField(
        max_length=50,
        verbose_name="Shift"
    )
    start_date = models.DateTimeField(verbose_name="Start Time")
    end_date = models.DateTimeField(verbose_name="End Time")
    received_date = models.DateTimeField(verbose_name="Received Time")
    total_time = models.DecimalField(
        max_digits=20,
        decimal_places=4,
        null=True,
        verbose_name="Total Time"
    )
    problem_description = models.TextField(verbose_name="Problem")
    notes = models.TextField(verbose_name="Notes")


    sub_equipments = models.JSONField(
    default=list,
    blank=True,
    null=True,
    verbose_name="Sub Equipments"
)
    


    used_spare_part = models.CharField(
        max_length=100,
        verbose_name="Used Spare Part",
        null=True
    )
    required_spare_part = models.CharField(
        max_length=100,
        verbose_name="Required Spare Part",
        null=True
    )
    operator_emp_code = models.CharField(
        max_length=100,
        verbose_name="Operator Emp code",
        null=True
    )
    operator_name = models.CharField(
        max_length=100,
        verbose_name="Operator Name"
    )
    operator_dept = models.CharField(
        max_length=100,
        verbose_name="Operator Dept"
    )
    maintenance_emp_code = models.CharField(
        max_length=100,
        verbose_name="Maintenance Emp Code",
        null=True
    )
    maintenance_name = models.CharField(
        max_length=100,
        verbose_name="Maintenance Name")
    maintenance_dept = models.CharField(
        max_length=100,
        verbose_name="Maintenance Dept")

    class Meta:
        """Meta for this Model."""

        db_table = 'restapi_breakdownslip'
        verbose_name='breakdown slip'

    def __str__(self):
        """Represention name of DB model."""
        return self.slip_number
