function autoFillMachinesbyLine(lineId, token){
    let url = `/api/v1/lines/${lineId}/machines`;
    $('#id_machine_name').html("").append(`<option value="">Select Machine</option>`);
    $.ajax({
        type:"GET",
        url:url,
        headers:{'Authorization':`token ${token}`},
        success:function(data){
            for(const machine of data){
                $('#id_machine_name').append(`<option value="${machine.id}">${machine.name}</option>`);
            }
        },
        error:function(err){
            console.log(err);
        }
    });
}
function autoFillSubEquipsbyMachine(machineId, token){
    let url = `/api/v1/machines/${machineId}/sub_equips`;
    $('#id_micro_categ_level_1').html("").append(`<option value="">Select Level 1</option>`);
    $.ajax({
        type:"GET",
        url:url,
        headers:{'Authorization':`token ${token}`},
        success:function(data){
            for(const subEquip of data){
                $('#id_micro_categ_level_1').append(`<option value="${subEquip.id}">${subEquip.name}</option>`);
            }
        },
        error:function(err){
            console.log(err);
        }
    });
}
function autoFillChildSubEquips(subEquipId, token){
    let url = `/api/v1/sub_equips/${subEquipId}/childs`;
    $('#id_micro_categ_level_2').html("").append(`<option value="">Select Machine</option>`);
    $.ajax({
        type:"GET",
        url:url,
        headers:{'Authorization':`token ${token}`},
        success:function(data){
            for(const childSubEquip of data){
                $('#id_micro_categ_level_2').append(`<option value="${childSubEquip.id}">${childSubEquip.name}</option>`);
            }
        },
        error:function(err){
            console.log(err);
        }
    });
}
function loadLines(token){
    let url = `/api/v1/lines`;
    $('#id_line_name').html("").append(`<option value="">Select Line</option>`);
    $.ajax({
        type:"GET",
        url:url,
        headers:{'Authorization':`token ${token}`},
        success:function(data){
            for(const line of data){
                $('#id_line_name').append(`<option value="${line.id}">${line.name}</option>`);
            }
        },
        error:function(err){
            console.log(err);
        }
    });
}
function loadDepartments(token){
    let url = `/api/v1/departments`;
    $('#id_operator_dept').html("").append(`<option value="">Select Department</option>`);
    $('#id_maintenance_dept').html("").append(`<option value="">Select Department</option>`);
    $.ajax({
        type:"GET",
        url:url,
        headers:{'Authorization':`token ${token}`},
        success:function(data){
            for(const dept of data){
                $('#id_operator_dept').append(`<option value="${dept.id}">${dept.name}</option>`);
                $('#id_maintenance_dept').append(`<option value="${dept.id}">${dept.name}</option>`);
            }
            $('#id_operator_dept option[value="4"]').prop('selected', true);
        },
        error:function(err){
            console.log(err);
        }
    });
}
function loadSpareParts(token){
    let url = `/api/v1/spareparts`;
    $('#id_used_spare_part').html("").append(`<option value="">Select Spare</option>`);
    $('#id_reqd_spare_part').html("").append(`<option value="">Select Spare</option>`);
    $.ajax({
        type:"GET",
        url:url,
        headers:{'Authorization':`token ${token}`},
        success:function(data){
            for(const spare of data){
                $('#id_used_spare_part').append(`<option value="${spare.id}">${spare.full_name}</option>`);
                $('#id_reqd_spare_part').append(`<option value="${spare.id}">${spare.full_name}</option>`);
            }
        },
        error:function(err){
            console.log(err);
        }
    });
}
function calculateTotalTime(){
    let startDateStr = $('#id_start_date').val();
    let endDateStr = $('#id_end_date').val();
    if (startDateStr && endDateStr){
        let startDate = new Date(startDateStr);
        let endDate = new Date(endDateStr);
        // get a difference in millseconds
        let diff = endDate.getTime() - startDate.getTime();
        let diffInMins = diff / (1000*60)
        $('#id_total_time').val(diffInMins);
    }
}

$(document).ready(function() {

    $('#bdslipform').find('input').addClass('form-control');
    $('#bdslipform').find('textarea').attr("rows", 3).addClass('form-control');
    $('#bdslipform').find('select').addClass('form-select');
    $('#id_total_time').attr('readonly', true);
    var token = $('#bdslipform').data('token');
    loadLines(token);
    loadDepartments(token);
    loadSpareParts(token);
    // Autofill machines of particular line.
    $('#id_line_name').change(function(e){
        autoFillMachinesbyLine(this.selectedOptions[0].value, token );
    });
    // Autofill level 1 sub equipments of particular machine.
    $('#id_machine_name').change(function(e){
        autoFillSubEquipsbyMachine(this.selectedOptions[0].value, token);
    });
    // Autofill level 2 sub equipments of level 1 sub equipment.
    $('#id_micro_categ_level_1').change(function(e){
        autoFillChildSubEquips(this.selectedOptions[0].value, token);
    });
    $('#id_start_date').change(function(e){
        calculateTotalTime();
    });
    $('#id_end_date').change(function(e){
        calculateTotalTime();
    });
    $(".form_datetime").datetimepicker({
        format: "dd M yyyy HH:ii P",
        showMeridian: true,
        autoclose:true,
        minuteStep: 1,
    });

});