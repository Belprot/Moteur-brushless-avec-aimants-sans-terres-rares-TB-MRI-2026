#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref/MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG.FLU')

selectCurrentStep(activeScenario=Scenario['TEST_SANS_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-6.0',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

EvolutiveCurve2D(name='SENSOR_MAGNET_OK_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=28.25),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-6.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=2000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['SENSOR_MAGNET_OK'])

Curve2d['SENSOR_MAGNET_OK_1'].visible=0

Scenario['PLACEMENT_CAPTEUR'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref/MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG.FLU')

selectCurrentStep(activeScenario=Scenario['PLACEMENT_CAPTEUR'],
                  parameterValue=['POS_INI=0.0',
                                  'TIME=0.0'])

SensorPonctual(name='SENSOR_MAGNET_GOOD',
               spatialFormula='B',
               coordSys=CoordSys['MAGNET_1'],
               uvw=['0', '0'],
               regionFace='MAGNET_1',
               mechanicalSet=MechanicalSet['ROTOR'])


evaluateSensors()

selectCurrentStep(activeScenario=Scenario['TEST_SANS_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-6.0',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

EvolutiveCurve2D(name='SENSOR_MAGNET_GOOD_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=28.25),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-6.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=2000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['SENSOR_MAGNET_GOOD'])

EvolutiveCurve2D(name='SENSOR_MAGNET_OK_2',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=28.25),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-6.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=2000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['SENSOR_MAGNET_OK'])

Curve2d['SENSOR_MAGNET_GOOD_1'].visible=0

saveProject()

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-20.0',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['TEST_SANS_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-6.0',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-20.0',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

saveProject()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_ref_thickmag\induction_aimants_28_25A_2000rpm_deflux_thickmag.png',width=1000,height=1000)
closeProject()

exit()
