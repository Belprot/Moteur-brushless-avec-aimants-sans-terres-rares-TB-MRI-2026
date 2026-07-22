#! Flux2D 25.0
#! Tue Jul 07 13:23:42 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref/MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED_C.FLU')

displayIsovalues()

PathArcCenterAngle(name='mid_path_mag',
                   pathDiscretization=IntervalPathDiscretization(intervalNumber=1000),
                   color=Color['Red'],
                   visibility=Visibility['VISIBLE'],
                   coordSys=CoordSys['ROTOR'],
                   centerCoord=['0',
                                '0'],
                   angle=['-180',
                          '180'],
                   radius='ROTOR_DIA/2+MAGNET_THICK/2')


lastInstance = CompoundPath(name='mid_path_mag',
             paths=[Path['MID_PATH_MAG']],
             mechanicalSet=MechanicalSet['ROTOR'],
             color=Color['Turquoise'],
             visibility=Visibility['VISIBLE'])

cleanInvalidPaths()

cleanInvalidPaths()

Curve2d['SENSOR_MAGNET_OK_11'].visible=0

Curve2d['SENSOR_MAGNET_OK_16'].visible=0

Animation['ANIMATION_2'].visible=0

Curve2d['SENSOR_MAGNET_OK_17'].visible=0

saveProject()

SpatialCurve(name='SpatialCurve_1',
             compoundPath=CompoundPath['MID_PATH_MAG'],
             formula=['B*N'])

startMacroTransaction()
CompoundPath['MID_PATH_MAG'].paths=[Path['MID_PATH_MAG']]

CompoundPath['MID_PATH_MAG'].color=Color['Red']

endMacroTransaction()

cleanInvalidPaths()

PathArcCenterAngle(name='MID_PATH_MAG_1',
                   pathDiscretization=IntervalPathDiscretization(intervalNumber=1000),
                   color=Color['Red'],
                   visibility=Visibility['VISIBLE'],
                   coordSys=CoordSys['ROTOR'],
                   centerCoord=['0',
                                '0'],
                   angle=['-180',
                          '180'],
                   radius='ROTOR_DIA/2+0.5',
                   previousPath=Path['MID_PATH_MAG'])


CompoundPath['MID_PATH_MAG'].paths=[Path['MID_PATH_MAG'],
                                    Path['MID_PATH_MAG_1']]


cleanInvalidPaths()

CompoundPath['MID_PATH_MAG'].paths=[Path['MID_PATH_MAG'],
                                    Path['MID_PATH_MAG_1']]


cleanInvalidPaths()

SpatialCurve(name='SpatialCurve_2',
             compoundPath=CompoundPath['MID_PATH_MAG'],
             formula=['B*N'])

Curve2d['SPATIALCURVE_2'].visible=0

Curve2d['SPATIALCURVE_1'].visible=0

Path[5].setInvisible()

CompoundPath['MID_PATH_MAG'].paths=[Path['MID_PATH_MAG']]


cleanInvalidPaths()

PathArcCenterAngle(name='external_path_mag',
                   pathDiscretization=IntervalPathDiscretization(intervalNumber=1000),
                   color=Color['White'],
                   visibility=Visibility['VISIBLE'],
                   coordSys=CoordSys['ROTOR'],
                   centerCoord=['0',
                                '0'],
                   angle=['-180',
                          '180'],
                   radius='ROTOR_DIA/2+0.5')


lastInstance = CompoundPath(name='EXTERNAL_PATH_MAG',
             paths=[Path['EXTERNAL_PATH_MAG']],
             mechanicalSet=MechanicalSet['ROTOR'],
             color=Color['Red'],
             visibility=Visibility['VISIBLE'])

cleanInvalidPaths()

Path['EXTERNAL_PATH_MAG'].name='INTERNAL_PATH_MAG'


startMacroTransaction()
CompoundPath['EXTERNAL_PATH_MAG'].paths=[Path['INTERNAL_PATH_MAG']]

CompoundPath['EXTERNAL_PATH_MAG'].name='INTERNAL_PATH_MAG'

endMacroTransaction()

cleanInvalidPaths()

PathArcCenterAngle(name='INTERNAL_PATH_MAG_1',
                   pathDiscretization=IntervalPathDiscretization(intervalNumber=1000),
                   color=Color['White'],
                   visibility=Visibility['VISIBLE'],
                   coordSys=CoordSys['ROTOR'],
                   centerCoord=['0',
                                '0'],
                   angle=['-180',
                          '180'],
                   radius='ROTOR_DIA/2+MAGNET_THICK-0.5')


lastInstance = CompoundPath(name='EXTERNAL_PATH_MAG',
             paths=[Path['INTERNAL_PATH_MAG_1']],
             mechanicalSet=MechanicalSet['ROTOR'],
             color=Color['Red'],
             visibility=Visibility['VISIBLE'])

cleanInvalidPaths()

saveProjectAs('mot_ref_ndfeb_3mm_v1.FLU')

SpatialCurve(name='SpatialCurve_3',
             compoundPath=CompoundPath['INTERNAL_PATH_MAG'],
             formula=['B*N'])

SpatialCurve(name='internal',
             compoundPath=CompoundPath['INTERNAL_PATH_MAG'],
             formula=['B*N'])

SpatialCurve(name='external',
             compoundPath=CompoundPath['EXTERNAL_PATH_MAG'],
             formula=['B*N'])

displayIsovalues()

lastInstance = IsovalueSpatialGroup(name='ISOVAL_4',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_5',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1'],
                            Groupspatial['S_MOBILE_AIR']])

cleanInvalidPaths()

displayArrows()

Curve2d['SPATIALCURVE_3'].visible=0

SpatialCurve(name='mid',
             compoundPath=CompoundPath['MID_PATH_MAG'],
             formula=['B*N'])

saveProject()

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-20.0',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

Curve2d['EXTERNAL'].visible=0

Curve2d['INTERNAL'].visible=0

Curve2d['MID'].visible=0

SpatialCurve(name='MID_25A',
             compoundPath=CompoundPath['MID_PATH_MAG'],
             formula=['B*N'])

SpatialCurve(name='EXTERNAL_25A',
             compoundPath=CompoundPath['EXTERNAL_PATH_MAG'],
             formula=['B*N'])

SpatialCurve(name='INTERNAL_25A',
             compoundPath=CompoundPath['INTERNAL_PATH_MAG'],
             formula=['B*N'])

saveProject()

Curve2d['EXTERNAL_25A'].visible=0

Curve2d['INTERNAL_25A'].visible=0

Curve2d['MID_25A'].visible=0

result = Scenario['TEST_SANS_DEFLUX_1500RPM_28_25A'].clone(name='412RPM_5_65A')

startMacroTransaction()
Scenario['412RPM_5_65A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                    intervals=[IntervalStepNumber(minValue=0.0,
                                                                                  maxValue=0.0291262,
                                                                                  stepNumber=101)])
Scenario['412RPM_5_65A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                     value=5.65)
endMacroTransaction()

startMacroTransaction()
Scenario['412RPM_5_65A'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                     value=-4.0)
Scenario['412RPM_5_65A'].pilots['SPEED']=MonoValue(parameter=VariationParameter['SPEED'],
                                                   value=412.0)
endMacroTransaction()

Scenario['412RPM_5_65A'].solve(projectName='mot_ref_ndfeb_3mm_v1.FLU')

SpatialCurve(name='MID_5_65A',
             compoundPath=CompoundPath['MID_PATH_MAG'],
             formula=['B*N'])

SpatialCurve(name='EXT_5_65A',
             compoundPath=CompoundPath['EXTERNAL_PATH_MAG'],
             formula=['B*N'])

SpatialCurve(name='INT_5_65A',
             compoundPath=CompoundPath['INTERNAL_PATH_MAG'],
             formula=['B*N'])

Curve2d['INT_5_65A'].visible=0

Curve2d['MID_5_65A'].visible=0

Curve2d['EXT_5_65A'].visible=0

result = Scenario['412RPM_5_65A'].clone(name='600RPM_0A')

startMacroTransaction()
Scenario['600RPM_0A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                 intervals=[IntervalStepNumber(minValue=0.0,
                                                                               maxValue=0.02,
                                                                               stepNumber=101)])
Scenario['600RPM_0A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                  value=0.0)
Scenario['600RPM_0A'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                  value=0.0)
Scenario['600RPM_0A'].pilots['SPEED']=MonoValue(parameter=VariationParameter['SPEED'],
                                                value=600.0)
endMacroTransaction()

startMacroTransaction()
Scenario['600RPM_0A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                  value=0.0)
Scenario['600RPM_0A'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                  value=0.0)
endMacroTransaction()

Scenario['600RPM_0A'].solve(projectName='mot_ref_ndfeb_3mm_v1.FLU')

Scenario['600RPM_0A'].continueToSolve(projectName='mot_ref_ndfeb_3mm_v1.FLU',
                                      option='IterateOnNonConvergentSteps')

displayIsovalues()

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['600RPM_0A'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'TIME=0.0176'])

selectCurrentStep(activeScenario=Scenario['600RPM_0A'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

SpatialCurve(name='MID_0A',
             compoundPath=CompoundPath['MID_PATH_MAG'],
             formula=['B*N'])

SpatialCurve(name='EXT_0A',
             compoundPath=CompoundPath['EXTERNAL_PATH_MAG'],
             formula=['B*N'])

SpatialCurve(name='INT_0A',
             compoundPath=CompoundPath['INTERNAL_PATH_MAG'],
             formula=['B*N'])

saveProject()

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-20.0',
                                  'SPEED=2000.0',
                                  'TIME=9.6E-4'])

Curve2d['EXT_0A'].visible=0

Curve2d['INT_0A'].visible=0

Curve2d['MID_0A'].visible=0

SpatialCurve(name='SpatialCurve_4',
             compoundPath=CompoundPath['EXTERNAL_PATH_MAG'],
             formula=['B*N'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-20.0',
                                  'SPEED=2000.0',
                                  'TIME=0.00498'])

SpatialCurve(name='SpatialCurve_5',
             compoundPath=CompoundPath['EXTERNAL_PATH_MAG'],
             formula=['B*N'])

Curve2d['SPATIALCURVE_4'].visible=0

Curve2d['SPATIALCURVE_5'].visible=0

saveProject()

displayArrows()

startMacroTransaction()
CompoundPath['AIR_GAP_PATH'].paths=[Path['PATH_2']]

CompoundPath['AIR_GAP_PATH'].visibility=Visibility['INVISIBLE']

endMacroTransaction()

cleanInvalidPaths()

displayIsovalues()

displayIsovalues()

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-20.0',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

displayIsovalues()

IsovalueSpatialGroup['ISOVAL_5'].displayIsovalue()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\trace_mesure_induction.png',width=1200,height=400)
IsovalueSpatialGroup['ISOVAL_4'].displayIsovalue()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\trace_mesure_induction.png',width=1500,height=300)
selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-20.0',
                                  'SPEED=2000.0',
                                  'TIME=6.0E-5'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-20.0',
                                  'SPEED=2000.0',
                                  'TIME=1.2E-4'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-20.0',
                                  'SPEED=2000.0',
                                  'TIME=1.8E-4'])

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\trace_mesure_induction.png',width=1500,height=300)
selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_22_6A'],
                  parameterValue=['CURRENT=22.6',
                                  'POS_INI=-19.8',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

SpatialCurve(name='mid226',
             compoundPath=CompoundPath['MID_PATH_MAG'],
             formula=['B*N'])

SpatialCurve(name='ext226',
             compoundPath=CompoundPath['EXTERNAL_PATH_MAG'],
             formula=['B*N'])

SpatialCurve(name='INT226',
             compoundPath=CompoundPath['INTERNAL_PATH_MAG'],
             formula=['B*N',
                      'B*T'])

Curve2d['INT226'].visible=0

Curve2d['EXT226'].visible=0

Curve2d['MID226'].visible=0

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_16_95A'],
                  parameterValue=['CURRENT=16.95',
                                  'POS_INI=-19.4',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

CurveSpatial2D['EXT226','EXT_0A','EXT_5_65A','EXTERNAL','EXTERNAL_25A','INT226','INT_0A','INT_5_65A','INTERNAL','INTERNAL_25A','MID','MID226','MID_0A','MID_25A','MID_5_65A','SPATIALCURVE_1','SPATIALCURVE_2','SPATIALCURVE_3','SPATIALCURVE_4','SPATIALCURVE_5'].delete()
CurveVariation2D[ALL].delete()
saveProject()

SpatialCurve(name='ext16A',
             compoundPath=CompoundPath['EXTERNAL_PATH_MAG'],
             formula=['B*N'])

SpatialCurve(name='INT16A',
             compoundPath=CompoundPath['INTERNAL_PATH_MAG'],
             formula=['B*N'])

SpatialCurve(name='MID16A',
             compoundPath=CompoundPath['MID_PATH_MAG'],
             formula=['B*N'])

saveProject()

