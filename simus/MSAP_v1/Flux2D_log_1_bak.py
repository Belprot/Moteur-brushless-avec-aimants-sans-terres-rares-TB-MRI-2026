#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

Scenario['AAA'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

selectCurrentStep(activeScenario=Scenario['AAA'],
                  parameterValue=['TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['AAA'],
                  parameterValue=['TIME=0.013'])

selectCurrentStep(activeScenario=Scenario['AAA'],
                  parameterValue=['TIME=0.008'])

selectCurrentStep(activeScenario=Scenario['AAA'],
                  parameterValue=['TIME=0.003'])

selectCurrentStep(activeScenario=Scenario['AAA'],
                  parameterValue=['TIME=0.005'])

selectCurrentStep(activeScenario=Scenario['AAA'],
                  parameterValue=['TIME=0.008'])

VariationParameter['CURRENT'].referenceValue=5.25


EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.02)]),
                 formula=['TorqueElecMag(ROTOR)'])

DeleteAllResults(deletePostprocessingResults='yes')

closeProject()

exit()
