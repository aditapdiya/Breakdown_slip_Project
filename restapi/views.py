from django.shortcuts import (
    render,
    redirect,
    reverse
)
from django.contrib import messages

from restapi.models import (
    Department,
    BdLine,
    BdMachine,
    SparePart,
    SubEquipment,
    BreakdownSlip
)

from restapi.serializers import (
    DepartmentSerializer,
    BdLineSerializer,
    BdMachineSerializer,
    SparePartSerializer,
    SubEquipmentSerializer,
    BreakdownSlipSerializer
)

from rest_framework.response import Response
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.authentication import TokenAuthentication, SessionAuthentication
from rest_framework.permissions import IsAuthenticated
from restapi.forms import BdslipForm
from restapi.lib import create_breakdown_slip

# Create your views here.


@action(methods=['GET'], detail=False)
def index(request):
    """Index page."""
    context = {}
    if request.session.get('slip_no'):
        slip_number = request.session.get('slip_no')
        request.session.pop('slip_no')
        messages.add_message(
            request,
            messages.SUCCESS,
            f'Breakdown slip is created successfully with slip number: {slip_number}.'
        )
    return render(request, 'index.html', context)


@action(methods=['GET'], detail=False)
def create_new_bdslip(request):
    """Create a new Breakdown slip form."""
    context = {}
    if request.method == 'POST':
        created = create_breakdown_slip(request.POST)
        if created:
            request.session['slip_no'] = created
            # return redirect(reverse('index') + f'?slip={created}')
            return redirect(reverse('index'))
    else:
        form = BdslipForm()
        context['form'] = form
    return render(request, 'new_bdslip.html', context)


class DepartmentViewSet(viewsets.ModelViewSet):
    """View Set for BdLine."""

    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer

    authentication_classes = [TokenAuthentication, SessionAuthentication]
    permission_classes = [IsAuthenticated]


class BdLineViewSet(viewsets.ModelViewSet):
    """View Set for BdLine."""

    queryset = BdLine.objects.all()
    serializer_class = BdLineSerializer

    authentication_classes = [TokenAuthentication, SessionAuthentication]
    permission_classes = [IsAuthenticated]

    @action(methods=['GET'], detail=True)
    def machines(self, request, *args, **kwargs):
        """History."""
        line = self.get_object()
        machines = BdMachine.objects.filter(line_id=line)
        serializer = BdMachineSerializer(machines, many=True)
        return Response(serializer.data)


class BdMachineViewSet(viewsets.ModelViewSet):
    """View Set for BdLine."""

    queryset = BdMachine.objects.all()
    serializer_class = BdMachineSerializer

    authentication_classes = [TokenAuthentication, SessionAuthentication]
    permission_classes = [IsAuthenticated]

    @action(methods=['GET'], detail=True)
    def sub_equips(self, request, *args, **kwargs):
        """History."""
        machine = self.get_object()
        sub_equips = SubEquipment.objects.filter(machine_id=machine)
        serializer = SubEquipmentSerializer(sub_equips, many=True)
        return Response(serializer.data, status=200)


class SparePartViewSet(viewsets.ModelViewSet):
    """View Set for BdLine."""

    queryset = SparePart.objects.all()
    serializer_class = SparePartSerializer

    authentication_classes = [TokenAuthentication, SessionAuthentication]
    permission_classes = [IsAuthenticated]


class SubEquipmentViewSet(viewsets.ModelViewSet):
    """View Set for BdLine."""

    queryset = SubEquipment.objects.all()
    serializer_class = SubEquipmentSerializer

    authentication_classes = [TokenAuthentication, SessionAuthentication]
    permission_classes = [IsAuthenticated]

    @action(methods=['GET'], detail=True)
    def childs(self, request, *args, **kwargs):
        """History."""
        sub_equipment = self.get_object()
        serializer = SubEquipmentSerializer(sub_equipment.childs, many=True)
        return Response(serializer.data, status=200)


class BreakdownSlipViewSet(viewsets.ModelViewSet):
    """View Set for BdLine."""

    queryset = BreakdownSlip.objects.all()
    serializer_class = BreakdownSlipSerializer

    authentication_classes = [TokenAuthentication, SessionAuthentication]
    permission_classes = [IsAuthenticated]
