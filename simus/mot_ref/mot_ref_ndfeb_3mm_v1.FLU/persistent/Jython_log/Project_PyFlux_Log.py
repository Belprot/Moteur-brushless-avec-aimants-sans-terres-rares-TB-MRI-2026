#! Flux2D 25.0
#! Tue Jul 07 18:52:08 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref/mot_ref_ndfeb_3mm_v1.FLU')

displayIsovalues()

Line[114,140,157,174,57,191,63,69,208,33,39,45,51,104,24,25,259,242,225,75,81,87,18,7,354,318,68,74,319,80,320,86,321,92,26,27,311,32,312,38,313,352,44,314,315,50,56,316,62,317].setInvisible()

Line[114,140,157,174,57,191,63,69,208,33,39,45,51,104,24,25,259,242,225,75,81,87,18,7,354,318,68,74,319,80,320,86,321,92,26,27,311,32,312,38,313,352,44,314,315,50,56,316,62,317,335,332,329,325,322,285,349,345,342,339].setInvisible()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_ref\moteur_ref_plan.png',width=1500,height=1500)
saveProject()

#! Thu Jul 16 17:20:58 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref/mot_ref_ndfeb_3mm_v1.FLU')

exportDXF(fileName='../../documentation_produite/ref_NdFeB')

exportDXF(fileName='../../documentation_produite/mot_ref_NdFeB')

saveProject()

#! Thu Jul 23 10:56:44 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref/mot_ref_ndfeb_3mm_v1.FLU')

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

