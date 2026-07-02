#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref/MSAP_v1.0_A_THICKER_MOT_DEFLUX_A.FLU')

startMacroTransaction()
Scenario['BALAYAGE_ANGLE_INIT'].addPilot(pilot=MonoValue(parameter=VariationParameter['CURRENT'],
                                                         value=28.25))
Scenario['BALAYAGE_ANGLE_INIT'].pilots['POS_INI']=MultiValues(parameter=VariationParameter['POS_INI'],
                                                              intervals=[IntervalStepValue(minValue=-20.0,
                                                                                           maxValue=0.0,
                                                                                           stepValue=1.0)])
endMacroTransaction()

Scenario['BALAYAGE_ANGLE_INIT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref/MSAP_v1.0_A_THICKER_MOT_DEFLUX_A.FLU')

saveProject()

saveProjectAs('../mot_ref_ferrites/mot_ref_ferrites_v1.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

Scenario['PERIODE_ET_DEMI'].delete()
Scenario['ONDULATION_COUPLE_IREF_32_5DEG'].delete()
Scenario['ONDULATION_COUPLE','COURANT_MAX'].delete()
startMacroTransaction()
Scenario['BALAYAGE_ANGLE_INIT'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                         value=2000.0))
endMacroTransaction()

saveProject()

Scenario['BALAYAGE_ANGLE_INIT'].solve(projectName='../mot_ref_ferrites/mot_ref_ferrites_v1.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Material['N35H_MAGNET'].propertyBH=PropertyBhMagnetOneDirection(br='0.44',
                                                                mur='1.354')

Material['N35H_MAGNET'].name='FB6N_MAGNET'

endMacroTransaction()

Scenario['BALAYAGE_ANGLE_INIT'].solve(projectName='../mot_ref_ferrites/mot_ref_ferrites_v1.FLU')

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-20.0,
                                                                                 limitMax=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=28.25),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=2000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['TorqueElecMag(ROTOR)'])

Scenario(name='DEFLUX_2000RPM_28_25A')

startMacroTransaction()

Scenario['DEFLUX_2000RPM_28_25A'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                             intervals=[IntervalStepNumber(minValue=0.0,
                                                                                           maxValue=0.006,
                                                                                           stepNumber=51)]))

Scenario['DEFLUX_2000RPM_28_25A'].addPilot(pilot=MonoValue(parameter=VariationParameter['CURRENT'],
                                                           value=28.25))

Scenario['DEFLUX_2000RPM_28_25A'].addPilot(pilot=MonoValue(parameter=VariationParameter['POS_INI'],
                                                           value=-19.5))

Scenario['DEFLUX_2000RPM_28_25A'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                           value=2000.0))

endMacroTransaction()

Scenario['DEFLUX_2000RPM_28_25A'].printConfiguration(mode=-1)

Scenario['DEFLUX_2000RPM_28_25A'].solve(projectName='../mot_ref_ferrites/mot_ref_ferrites_v1.FLU')

saveProject()

displayIsovalues()

displayIsovalues()

lastInstance = GroupRegionFace(name='Groupspatial_1',
                regionface=[RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_7'],
                            RegionFace['MAGNET_8']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

saveProject()

saveProject()

displayIsovalues()

DeleteAllResults(deletePostprocessingResults='yes')

Line[284,326].setVisible()

Line[ALL].setVisible()

Point[ALL].setVisible()

closeProject()

exit()
