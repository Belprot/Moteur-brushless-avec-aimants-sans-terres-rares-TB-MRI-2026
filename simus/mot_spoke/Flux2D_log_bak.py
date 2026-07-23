#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.8.FLU')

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

saveProjectAs('../mot_ref_smfen/mot_spoke_t2_smfen_v2.FLU')

result = FaceAutomatic[7,64,70,66,65].propagate(transformation=Transf['TRS_ROTOR_2'],
          repetitionNumber=9,
          buildingOption='FacesWithMeshGenerator',
          regionPropagation='None')

buildFaces()

FaceAutomatic[106,7,65,76,114,75,113,74,112,73,111,72,110,71,109,69,108,107,67,68].region=RegionFace['ROTOR_IRON']


lastInstance = Material(name='ALU',
         propertyBH=PropertyBhLinear(mur='1'))

FaceAutomatic[105,66,97,98,99,100,101,102,103,104].region=RegionFace['NON_MAG_MAT']


FaceAutomatic[105,66,97,98,99,100,101,102,103,104].color=Color['Black']


RegionFace['NON_MAG_MAT'].magneticTransient2D=MagneticTransient2DFaceMagnetic(material=Material['ALU'])


RegionFace['NON_MAG_MAT'].color=Color['Green_Dark']


FaceAutomatic[85,115,64,77,78,79,116,80,81,82,83,84].region=RegionFace['MOBILE_AIR']


meshDomain()

deleteMesh()

Face[96].region=RegionFace['MAGNET_2']


Face[96].color=Color['Turquoise']


Face[95].region=RegionFace['MAGNET_3']


Face[92].region=RegionFace['MAGNET_4']


Face[91].region=RegionFace['MAGNET_5']


Face[90].region=RegionFace['MAGNET_6']


Face[89].region=RegionFace['MAGNET_7']


Face[88].region=RegionFace['MAGNET_8']


Face[87].region=RegionFace['MAGNET_9']


Face[86].region=RegionFace['MAGNET_10']


Face[86].color=Color['Turquoise']


Face[96].color=Color['Magenta']


Face[86].color=Color['Magenta']


saveProject()

saveProject()

saveProjectAs('../mot_ref_smfen/mot_spoke_t2_smfen_v2_export.FLU')

closeProject()

exit()
