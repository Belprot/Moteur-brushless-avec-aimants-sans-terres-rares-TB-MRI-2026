#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_thickmag_9mm_nonlinear_v1.FLU')

lastInstance = GroupRegionFace(name='Groupspatial_1',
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

lastInstance = IsovalueSpatialGroup(name='ISOVAL_2',
                     formula='BRMIN_6',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

selectCurrentStep(activeScenario=Scenario['TEST_DEMAG'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.5',
                                  'SPEED=2000.0',
                                  'TIME=2.4E-4'])

DemagnetizationRatio['DEMAGNETIZATION_1','DEMAGNETIZATION_2','DEMAGNETIZATION_3'].delete()
closeProject()

exit()
