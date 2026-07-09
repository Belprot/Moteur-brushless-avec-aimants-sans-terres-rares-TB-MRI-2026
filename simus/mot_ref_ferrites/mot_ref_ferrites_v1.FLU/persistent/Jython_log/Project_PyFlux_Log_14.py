#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_ref_ferrites\mot_ref_ferrites_v1.FLU\persistent\Jython_log\Project_PyFlux_Log_13.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Mon Jul 06 15:42:59 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_v1.FLU')

selectCurrentStep(activeScenario=Scenario['DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.5',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

displayArrows()

displayIsovalues()

displayIsovalues()

saveProject()

#! Wed Jul 08 14:05:38 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_v1.FLU')

displayArrows()

PathArcCenterAngle(name='MID',
                   pathDiscretization=IntervalPathDiscretization(intervalNumber=1000),
                   color=Color['White'],
                   visibility=Visibility['VISIBLE'],
                   coordSys=CoordSys['ROTOR'],
                   centerCoord=['0',
                                '0'],
                   angle=['-180',
                          '180'],
                   radius='ROTOR_DIA/2+MAGNET_THICK/2')


lastInstance = CompoundPath(name='MID_PATH',
             paths=[Path['MID']],
             mechanicalSet=MechanicalSet['ROTOR'],
             color=Color['Red'],
             visibility=Visibility['VISIBLE'])

cleanInvalidPaths()

PathArcCenterAngle(name='EXT',
                   pathDiscretization=IntervalPathDiscretization(intervalNumber=1000),
                   color=Color['White'],
                   visibility=Visibility['VISIBLE'],
                   coordSys=CoordSys['ROTOR'],
                   centerCoord=['0',
                                '0'],
                   angle=['-180',
                          '180'],
                   radius='ROTOR_DIA/2+MAGNET_THICK-0.5')


lastInstance = CompoundPath(name='EXT_PATH',
             paths=[Path['EXT']],
             mechanicalSet=MechanicalSet['ROTOR'],
             color=Color['Red'],
             visibility=Visibility['VISIBLE'])

cleanInvalidPaths()

PathArcCenterAngle(name='INT',
                   pathDiscretization=IntervalPathDiscretization(intervalNumber=1000),
                   color=Color['White'],
                   visibility=Visibility['VISIBLE'],
                   coordSys=CoordSys['ROTOR'],
                   centerCoord=['0',
                                '0'],
                   angle=['-180',
                          '180'],
                   radius='ROTOR_DIA/2+0.5')


lastInstance = CompoundPath(name='INT_PATH',
             paths=[Path['INT']],
             mechanicalSet=MechanicalSet['ROTOR'],
             color=Color['Red'],
             visibility=Visibility['VISIBLE'])

cleanInvalidPaths()

saveProject()

CompoundPath['TEST'].setInvisible()

CompoundPath['AIR_GAP_PATH'].setInvisible()

saveProject()

SpatialCurve(name='SpatialCurve_1',
             compoundPath=CompoundPath['EXT_PATH'],
             formula=['B*N'])

SpatialCurve(name='SpatialCurve_2',
             compoundPath=CompoundPath['MID_PATH'],
             formula=['B*N'])

SpatialCurve(name='SpatialCurve_3',
             compoundPath=CompoundPath['INT_PATH'],
             formula=['B*N'])

saveProject()

lastInstance = GroupRegionFace(name='Groupspatial_2',
                regionface=[RegionFace['MAGNET_8'],
                            RegionFace['MOBILE_AIR']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_2',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['1_DOMAIN'],
                            Groupspatial['GROUPSPATIAL_2']])

displayIsovalues()

displayIsovalues()

displayArrows()

displayIsovalues()

displayIsolines()

displayIsovalues()

displayIsolines()

displayIsolines()

displayArrows()

displayIsolines()

displayArrows()

selectCurrentStep(activeScenario=Scenario['853RPM_28_25A_OMEGABASE'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-4.0',
                                  'SPEED=853.0',
                                  'TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.5',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

displayIsovalues()

displayArrows()

displayArrows()

saveProject()

#! Wed Jul 08 19:28:48 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_v1.FLU')

displayArrows()

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['853RPM_5_65_OMEGABASE'],
                  parameterValue=['CURRENT=5.65',
                                  'POS_INI=-4.0',
                                  'SPEED=853.0',
                                  'TIME=0.0'])

result = Scenario['600RPM_0A'].clone(name='600RPM_IMAX_SANS_DEMAG')

startMacroTransaction()
Scenario['600RPM_IMAX_SANS_DEMAG'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                              intervals=[IntervalStepNumber(minValue=0.0,
                                                                                            maxValue=0.005,
                                                                                            stepNumber=11)])
Scenario['600RPM_IMAX_SANS_DEMAG'].pilots['CURRENT']=MultiValues(parameter=VariationParameter['CURRENT'],
                                                                 intervals=[IntervalStepValue(minValue=3.0,
                                                                                              maxValue=5.0,
                                                                                              stepValue=0.5)])
Scenario['600RPM_IMAX_SANS_DEMAG'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                               value=0.0)
endMacroTransaction()

Scenario['600RPM_IMAX_SANS_DEMAG'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_v1.FLU')

Scenario['600RPM_IMAX_SANS_DEMAG'].deleteAllResults()

startMacroTransaction()
Scenario['600RPM_IMAX_SANS_DEMAG'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                              intervals=[IntervalStepNumber(minValue=0.0,
                                                                                            maxValue=0.001,
                                                                                            stepNumber=5)])
Scenario['600RPM_IMAX_SANS_DEMAG'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                               value=0.0)
endMacroTransaction()

startMacroTransaction()
Scenario['600RPM_IMAX_SANS_DEMAG'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                               value=0.0)
endMacroTransaction()

Scenario['600RPM_IMAX_SANS_DEMAG'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_v1.FLU')

selectCurrentStep(activeScenario=Scenario['600RPM_IMAX_SANS_DEMAG'],
                  parameterValue=['CURRENT=4.5',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'TIME=0.001'])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_3',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

selectCurrentStep(activeScenario=Scenario['600RPM_IMAX_SANS_DEMAG'],
                  parameterValue=['CURRENT=4.5',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'TIME=2.5E-4'])

selectCurrentStep(activeScenario=Scenario['600RPM_IMAX_SANS_DEMAG'],
                  parameterValue=['CURRENT=4.0',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'TIME=2.5E-4'])

saveProject()

saveProject()

#! Wed Jul 08 22:49:29 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_v1.FLU')

startMacroTransaction()
Scenario['BALAYAGE_ANGLE_INIT'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                            value=3.5)
endMacroTransaction()

Scenario['BALAYAGE_ANGLE_INIT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_v1.FLU')

EvolutiveCurve3D(name='EvolutiveCurve3D_2',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-20.0,
                                                                                 limitMax=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=3.5),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=2000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['TorqueElecMag(ROTOR)'])

result = Scenario['DEFLUX_2000RPM_28_25A'].clone(name='DEFLUX_2000RPM_3_5A')

startMacroTransaction()
Scenario['DEFLUX_2000RPM_3_5A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                            value=3.5)
Scenario['DEFLUX_2000RPM_3_5A'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                            value=-14.0)
endMacroTransaction()

Scenario['DEFLUX_2000RPM_3_5A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_v1.FLU')

saveProject()

