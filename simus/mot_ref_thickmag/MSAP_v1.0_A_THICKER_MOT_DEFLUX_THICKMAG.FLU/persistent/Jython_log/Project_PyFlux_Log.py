#! Flux2D 25.0
#! Tue Jun 30 22:54:19 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref/MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED_C.FLU')

displayIsovalues()

DeleteAllResults(deletePostprocessingResults='yes')

saveProjectAs('MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG.FLU')

deleteMesh()

meshDomain()

deleteMesh()

ParameterGeom['ROTOR_DIA'].expression='62'


ParameterGeom['MAGNET_THICK'].expression='4.5'


result = PointPropagated[59].computePointDistance(point=[Point[305]])

saveProject()

meshDomain()

saveProject()

SensorPonctual['SENSOR_MAGNET_2','SENSOR_MAGNET_1','SENSOR_MAGNET_TEST_STAT_1'].delete()
Scenario['TEST_SANS_DEFLUX_2000RPM_28_25A'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG.FLU')

saveProject()

displayIsovalues()

lastInstance = GroupRegionFace(name='magnets',
                regionface=[RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_7'],
                            RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_1']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['MAGNETS']])

selectCurrentStep(activeScenario=Scenario['TEST_SANS_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-6.0',
                                  'SPEED=2000.0',
                                  'TIME=0.0054'])

selectCurrentStep(activeScenario=Scenario['TEST_SANS_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-6.0',
                                  'SPEED=2000.0',
                                  'TIME=0.00594'])

saveProject()

saveProject()

Scenario['TEST_DEFLUX_2000RPM_28_25A'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG.FLU')

saveProject()

#! Wed Jul 01 08:26:26 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref/MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG.FLU')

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

#! Wed Jul 01 15:01:56 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref/MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG.FLU')

saveProject()

