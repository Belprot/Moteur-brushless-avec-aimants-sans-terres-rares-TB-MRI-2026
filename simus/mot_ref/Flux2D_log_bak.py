#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref/MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED_C.FLU')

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

closeProject()

exit()
