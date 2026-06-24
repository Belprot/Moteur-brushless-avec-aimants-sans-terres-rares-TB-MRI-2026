#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\MSAP_v1\MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG.FLU\persistent\Jython_log\Project_PyFlux_Log_14.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

saveProjectAs('MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG.FLU')

Curve2d['SENSOR_MAGNET_OK_11'].visible=0

Curve2d['SENSOR_MAGNET_OK_16'].visible=0

Curve2d['SENSOR_MAGNET_OK_17'].visible=0

Curve2d['SENSOR_MAGNET_OK_18'].visible=0

saveProject()

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['ROTOR_DIA'].expression='63'


ParameterGeom['MAGNET_THICK'].expression='4'


saveProject()

saveProject()

