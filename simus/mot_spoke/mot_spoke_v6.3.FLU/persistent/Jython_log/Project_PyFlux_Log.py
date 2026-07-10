#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_spoke\mot_spoke_v6.3.FLU\persistent\Jython_log\Project_PyFlux_Log_20.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

saveProjectAs('mot_spoke_v6.3.FLU')

deleteMesh()

ParameterGeom['MAG_THIC_A'].expression='9'


saveProject()

meshDomain()

Scenario['600RPM_5_65A'].solve(projectName='mot_spoke_v6.3.FLU')

displayIsovalues()

Scenario['600RPM_5_65A'].deleteAllResults()

result = Scenario['600RPM_5_65A'].clone(name='600RPM_11_3A')

startMacroTransaction()
Scenario['600RPM_11_3A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                     value=11.3)
endMacroTransaction()

Scenario['600RPM_11_3A'].solve(projectName='mot_spoke_v6.3.FLU')

displayIsovalues()

displayIsolines()

displayIsovalues()

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['MAG_LEN'].expression='18'


ParameterGeom['ROT_TIP_GAP'].expression='5'


ParameterGeom['MAG_THIC_B'].expression='8'


ParameterGeom['MAG_THIC_A'].expression='10'


ParameterGeom['MAG_THIC_A'].expression='8'


ParameterGeom['MAG_THIC_A'].expression='9'


ParameterGeom['FLU_BAR_BEG_THI'].expression='7'


ParameterGeom['FLU_BAR_BEG_THI'].expression='8'


ParameterGeom['FLU_BAR_BEG_THI'].expression='9'


ParameterGeom['FLU_BAR_LEN'].expression='15'


checkMesh()

meshDomain()

Scenario['600RPM_11_3A'].solve(projectName='mot_spoke_v6.3.FLU')

displayIsovalues()

displayIsolines()

displayIsovalues()

displayIsolines()

Scenario['600RPM_11_3A'].deleteAllResults()

deleteMesh()

ParameterGeom['ROT_BEG_GAP_DEPT'].expression='2'


ParameterGeom['ROT_TIP_DEP'].expression='2'


ParameterGeom['ROT_TIP_DEP'].expression='2.5'


saveProject()

checkMesh()

meshDomain()

Scenario(name='Flux_barrier')

startMacroTransaction()

Scenario['Flux_barrier'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                    intervals=[IntervalStepNumber(minValue=0.0,
                                                                                  maxValue=0.001,
                                                                                  stepNumber=2)]))

Scenario['Flux_barrier'].addPilot(pilot=MonoValue(parameter=VariationParameter['CURRENT'],
                                                  value=5.65))

Scenario['Flux_barrier'].addPilot(pilot=MultiValues(parameter=VariationParameter['FLU_BAR_LEN'],
                                                    intervals=[IntervalStepValue(minValue=0.0,
                                                                                 maxValue=15.0,
                                                                                 stepValue=5.0)]))

Scenario['Flux_barrier'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                  value=600.0))

endMacroTransaction()

Scenario['Flux_barrier'].printConfiguration(mode=-1)

meshDomain()

#! Fri Jul 10 10:51:28 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.3.FLU')

displayIsovalues()

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['FLUX_BARRIER'],
                  parameterValue=['FLU_BAR_LEN=0.0',
                                  'CURRENT=5.65',
                                  'SPEED=600.0',
                                  'TIME=0.001'])

displayIsovalues()

displayIsovalues()

displayIsolines()

displayIsolines()

displayIsovalues()

displayIsovalues()

saveProject()

