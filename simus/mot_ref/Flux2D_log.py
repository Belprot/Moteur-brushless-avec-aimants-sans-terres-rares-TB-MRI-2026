#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref/mot_ref_ndfeb_3mm_v1.FLU')

displayIsovalues()

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_700RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-18.0',
                                  'SPEED=700.0',
                                  'TIME=0.0'])

lastInstance = GroupRegionFace(name='Groupspatial_2',
                regionface=[RegionFace['STATOR_IRON'],
                            RegionFace['ROTOR_IRON']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_6',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_2']])

saveProject()

closeProject()

exit()
