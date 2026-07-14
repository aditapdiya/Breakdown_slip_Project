from rest_framework import routers
from restapi.views import (
    DepartmentViewSet,
    BdLineViewSet,
    BdMachineViewSet,
    SparePartViewSet,
    SubEquipmentViewSet,
    BreakdownSlipViewSet,
)
"""
API URLs
$host/api/v1/lines/
$host/api/v1/lines/<int:id>
$host/api/v1/lines/<int:id>/machines
$host/api/v1/departments/
$host/api/v1/departments/<int:id>
$host/api/v1/machines/
$host/api/v1/machines/<int:id>
$host/api/v1/machines/<int:id>/sub_equips
$host/api/v1/sub_equips/
$host/api/v1/sub_equips/<int:id>
$host/api/v1/sub_equips/<int:id>/childs
$host/api/v1/breakdown_slips/
$host/api/v1/breakdown_slips/<int:id>
$host/api/v1/spareparts/
$host/api/v1/spareparts/<int:id>

"""

router = routers.DefaultRouter()
router.register('lines', BdLineViewSet)
router.register('departments', DepartmentViewSet)
router.register('machines', BdMachineViewSet)
router.register('spareparts', SparePartViewSet)
router.register('sub_equips', SubEquipmentViewSet)
router.register('breakdown_slips', BreakdownSlipViewSet)
