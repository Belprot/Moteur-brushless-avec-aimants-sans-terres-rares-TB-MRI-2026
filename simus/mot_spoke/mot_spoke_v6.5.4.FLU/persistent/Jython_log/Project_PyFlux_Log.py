#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_spoke\mot_spoke_v6.5.4.FLU\persistent\Jython_log\Project_PyFlux_Log_24.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

saveProjectAs('mot_spoke_v6.5.4.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['RFB1'].expression='10'


ParameterGeom['ANG_FB'].expression='20'


ParameterGeom['RFB1'].expression='15'


ParameterGeom['RFB1'].expression='17'


meshDomain()

Scenario['600RPM_11_3A'].solve(projectName='mot_spoke_v6.5.4.FLU')

displayIsovalues()

displayIsolines()

displayIsovalues()

DeleteAllResults(deletePostprocessingResults='yes')

saveProject()

