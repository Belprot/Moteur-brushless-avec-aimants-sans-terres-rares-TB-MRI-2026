#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\MSAP_v2\MSAP_v2.4.FLU\persistent\Jython_log\Project_PyFlux_Log_2.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

saveProjectAs('MSAP_v2.4.FLU')

result = checkPhysic()

Scenario(name='ReferenceValues')

Scenario['ReferenceValues'].adaptive = InactivatedAdaptive()

Scenario['ReferenceValues'].solve(projectName='MSAP_v2.4.FLU')

displayIsovalues()

displayIsolines()

displayIsovalues()

saveProject()

displayArrows()

displayIsolines()

displayArrows()

displayIsovalues()

VariationParameter['CURRENT'].referenceValue=5.0


Scenario['REFERENCEVALUES'].deleteAllResults()

Scenario['REFERENCEVALUES'].solve(projectName='MSAP_v2.4.FLU')

displayIsovalues()

saveProject()

#! Sat May 09 10:20:10 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v2/MSAP_v2.4.FLU')

displayIsovalues()

displayIsolines()

displayIsolines()

displayIsovalues()

displayIsolines()

displayIsovalues()

displayIsovalues()

displayIsovalues()

displayIsovalues()

displayIsovalues()

displayIsolines()

displayIsovalues()

VariationParameter['CURRENT'].referenceValue=10.0


DeleteAllResults(deletePostprocessingResults='yes')

