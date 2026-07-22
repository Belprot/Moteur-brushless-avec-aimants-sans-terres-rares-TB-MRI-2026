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

