#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_v1.FLU')

Curve3d['EVOLUTIVECURVE3D_3'].visible=0

selectCurrentStep(activeScenario=Scenario['600RPM_IMAX_SANS_DEMAG'],
                  parameterValue=['CURRENT=4.5',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['600RPM_IMAX_SANS_DEMAG'],
                  parameterValue=['CURRENT=4.5',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'TIME=5.0E-4'])

startMacroTransaction()
Scenario['DEFLUX_2000RPM_4A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                          value=4.5)
Scenario['DEFLUX_2000RPM_4A'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                          value=-15.3)
Scenario['DEFLUX_2000RPM_4A'].name='DEFLUX_2000RPM_4_5A'
endMacroTransaction()

Scenario['DEFLUX_2000RPM_4_5A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_v1.FLU')

selectCurrentStep(activeScenario=Scenario['DEFLUX_2000RPM_4_5A'],
                  parameterValue=['CURRENT=4.5',
                                  'POS_INI=-15.3',
                                  'SPEED=2000.0',
                                  'TIME=8.4E-4'])

displayIsolines()

displayIsovalues()

displayIsolines()

saveProject()

closeProject()

exit()
