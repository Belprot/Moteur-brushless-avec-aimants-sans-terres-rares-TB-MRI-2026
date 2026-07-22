#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_spoke\mot_spoke_v6.8.FLU\persistent\Jython_log\Project_PyFlux_Log_29.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Mon Jul 20 10:49:39 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.8.FLU')

Curve2d['DEMAG5'].visible=0

Curve2d['SPATIALCURVE_2'].visible=0

Curve2d['DEMAG3'].visible=0

Curve2d['DEMAG4'].visible=0

Curve2d['DEMAG2'].visible=0

Curve2d['DEMAG1'].visible=0

result = Scenario['TEST_DEFLUX_2000RPM'].clone(name='DELFUX_2000RPM_5Amm2')

startMacroTransaction()
Scenario['DELFUX_2000RPM_5AMM2'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                             value=5.65)
Scenario['DELFUX_2000RPM_5AMM2'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                             value=-36.6)
endMacroTransaction()

startMacroTransaction()
Scenario['DELFUX_2000RPM_5AMM2'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                            intervals=[IntervalStepNumber(minValue=0.0,
                                                                                          maxValue=0.002,
                                                                                          stepNumber=10)])
endMacroTransaction()

Scenario['DELFUX_2000RPM_5AMM2'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.8.FLU')

Curve3d['PARAMETRIZEDSPATIALPATHCURVE3D_1'].visible=0

Curve3d['PARAMETRIZEDSPATIALPATHCURVE3D_2'].visible=0

ParametrizedSpatialPathCurve3D(name='ParametrizedSpatialPathCurve3D_3',
                               compoundPath=CompoundPath['DEMAG_1'],
                               evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                                           currentValue=5.65),
                                                                         SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                                           currentValue=-36.6),
                                                                         SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                                           currentValue=2000.0),
                                                                         SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                               limitMin=0.0,
                                                                                               limitMax=0.002)]),
                               formula=['B*N'])

Scenario['600RPM_11_3A'].deleteAllResults()

Scenario['DELFUX_2000RPM_5AMM2'].deleteAllResults()

startMacroTransaction()
Scenario['DELFUX_2000RPM_5AMM2'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                            intervals=[IntervalStepNumber(minValue=0.0,
                                                                                          maxValue=0.006,
                                                                                          stepNumber=51)])
endMacroTransaction()

#! Wed Jul 22 10:24:25 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.8.FLU')

saveProjectAs('../mot_ref_smfen/mot_spoke_t2_smfen.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

saveProject()

deleteMesh()

Material['FB6N_MAGNET'].propertyBH=PropertyBhMagnetOneDirection(br='0.75',
                                                                mur='1.15')


meshDomain()

Scenario['600RPM_5_65A'].solve(projectName='../mot_ref_smfen/mot_spoke_t2_smfen.FLU')

displayIsovalues()

displayIsolines()

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['RFB2'].expression='2'


saveProject()

meshDomain()

Scenario['600RPM_5_65A'].solve(projectName='../mot_ref_smfen/mot_spoke_t2_smfen.FLU')

displayIsovalues()

displayIsolines()

displayIsolines()

displayIsovalues()

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['RFB2'].expression='1'


ParameterGeom['RE2'].expression='8'


ParameterGeom['RE2'].expression='9'


saveProject()

meshDomain()

Scenario['600RPM_5_65A'].solve(projectName='../mot_ref_smfen/mot_spoke_t2_smfen.FLU')

displayIsolines()

displayIsovalues()

displayIsovalues()

displayIsolines()

displayIsovalues()

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['RE2'].expression='10'


ParameterGeom['RE3'].expression='6'


meshDomain()

Scenario['600RPM_5_65A'].solve(projectName='../mot_ref_smfen/mot_spoke_t2_smfen.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['ANG_FB'].expression='10'


ParameterGeom['RFB1'].expression='15'


ParameterGeom['RFB1'].expression='18'


ParameterGeom['RFB1'].expression='20'


ParameterGeom['RFB1'].expression='22'


ParameterGeom['RFB2'].expression='0.2'


saveProject()

Scenario['OPTI_FLUX_BAR'].delete()
Scenario['OPTI_TROU_ENTREFERE'].delete()
startMacroTransaction()
Scenario['BALAYAGE_ANGLE_INIT'].pilots['POS_INI']=MultiValues(parameter=VariationParameter['POS_INI'],
                                                              intervals=[IntervalStepValue(minValue=-40.0,
                                                                                           maxValue=0.0,
                                                                                           stepValue=2.0)])
Scenario['BALAYAGE_ANGLE_INIT'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                            value=5.65)
endMacroTransaction()

meshDomain()

Scenario['600RPM_5_65A'].solve(projectName='../mot_ref_smfen/mot_spoke_t2_smfen.FLU')

Scenario['BALAYAGE_ANGLE_INIT'].solve(projectName='../mot_ref_smfen/mot_spoke_t2_smfen.FLU')

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-40.0,
                                                                                 limitMax=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=5.65),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['TorqueElecMag(ROTOR)'])

Scenario['TRIANGLE_FLUX'].delete()
Scenario['PARAM_MAGNET_SIZE_2','PARAM_MAGNET_SIZE_3'].delete()
startMacroTransaction()
Scenario['PARAM_MAGNET_SIZE'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                         intervals=[IntervalStepNumber(minValue=0.0,
                                                                                       maxValue=0.001,
                                                                                       stepNumber=2)])
Scenario['PARAM_MAGNET_SIZE'].pilots['RE2']=MultiValues(parameter=VariationParameter['RE2'],
                                                        intervals=[IntervalStepValue(minValue=4.0,
                                                                                     maxValue=10.0,
                                                                                     stepValue=0.5)])
Scenario['PARAM_MAGNET_SIZE'].pilots['RE3']=MultiValues(parameter=VariationParameter['RE3'],
                                                        intervals=[IntervalStepValue(minValue=4.0,
                                                                                     maxValue=10.0,
                                                                                     stepValue=0.5)])
Scenario['PARAM_MAGNET_SIZE'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                          value=-22.0)
endMacroTransaction()

Scenario['PARAM_MAGNET_SIZE'].solve(projectName='../mot_ref_smfen/mot_spoke_t2_smfen.FLU')

saveProject()

EvolutiveCurve3D(name='EvolutiveCurve3D_2',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['RE2'],
                                                                                 limitMin=4.0,
                                                                                 limitMax=10.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['RE3'],
                                                                             currentValue=8.5),
                                                           SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=5.65),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-22.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.001)]),
                 formula=['TorqueElecMag(ROTOR)'])

EvolutiveCurve3D(name='EvolutiveCurve3D_3',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['RE2'],
                                                                                 limitMin=4.0,
                                                                                 limitMax=10.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['RE3'],
                                                                                 limitMin=4.0,
                                                                                 limitMax=8.5),
                                                           SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=5.65),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-22.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['TIME'],
                                                                             currentValue=0.0)]),
                 formula=['TorqueElecMag(ROTOR)'])

displayIsovalues()

result = PointPropagated[289].computePointDistance(point=[Point[265]])

selectCurrentStep(activeScenario=Scenario['PARAM_MAGNET_SIZE'],
                  parameterValue=['RE2=10.0',
                                  'RE3=7.0',
                                  'CURRENT=5.65',
                                  'POS_INI=-22.0',
                                  'SPEED=600.0',
                                  'TIME=0.001'])

selectCurrentStep(activeScenario=Scenario['PARAM_MAGNET_SIZE'],
                  parameterValue=['RE2=7.0',
                                  'RE3=7.0',
                                  'CURRENT=5.65',
                                  'POS_INI=-22.0',
                                  'SPEED=600.0',
                                  'TIME=0.001'])

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['RE2'],
                                                                             currentValue=7.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['RE3'],
                                                                             currentValue=7.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=5.65),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-22.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.001)]),
                 formula=['TorqueElecMag(ROTOR)'])

result = PointCoordinates[265].computePointDistance(point=[Point[289]])

Scenario['BALAYAGE_ANGLE_INIT'].deleteAllResults()

startMacroTransaction()
Scenario['BALAYAGE_ANGLE_INIT'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                           intervals=[IntervalStepNumber(minValue=0.0,
                                                                                         maxValue=0.001,
                                                                                         stepNumber=2)])
Scenario['BALAYAGE_ANGLE_INIT'].pilots['POS_INI']=MultiValues(parameter=VariationParameter['POS_INI'],
                                                              intervals=[IntervalStepValue(minValue=-45.0,
                                                                                           maxValue=-10.0,
                                                                                           stepValue=1.0)])
endMacroTransaction()

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['RE2'].expression='7'


ParameterGeom['RE3'].expression='7'


ParameterGeom['ANG_FB'].expression='45'


ParameterGeom['RFB1'].expression='5'


ParameterGeom['RFB2'].expression='2'


deleteMesh()

TransfRotation3AnglesPivotCoord['TRS_ROTOR_1'].deleteForce()
FaceAutomatic[7].delete()
FaceAutomatic[69].delete()
FaceAutomatic[68].delete()
FaceAutomatic[67].delete()
LineSegment[340].delete()
LineArcPivotCoord[341].delete()
LineSegment[348].delete()
LineSegment[345].delete()
LineSegment[283].delete()
LineSegment[334].delete()
LineSegment[346].delete()
LineSegment[347].delete()
LineArcPivotCoord[339].delete()
LineSegment[338].delete()
PointCoordinates[279,277,280,281,282,283].delete()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[275],
                      Point[247]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[276],
                      Point[248]],
            nature=Nature['STANDARD'])

FaceAutomatic[64].delete()
FaceAutomatic[65].delete()
LineSegment[284].delete()
buildFaces()

