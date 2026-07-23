#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_spoke\..\mot_ref_smfen\mot_spoke_t2_smfen_v2.FLU\persistent\Jython_log\Project_PyFlux_Log_30.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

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

#! Wed Jul 22 15:52:44 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_smfen/mot_spoke_t2_smfen_v2.FLU')

meshDomain()

Scenario['BALAYAGE_ANGLE_INIT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_smfen/mot_spoke_t2_smfen_v2.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

saveProject()

startMacroTransaction()
Scenario['TENSION_INDUITE_MOUVEMENT'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                                  value=0.0)
Scenario['TENSION_INDUITE_MOUVEMENT'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                                  value=0.0)
endMacroTransaction()

Scenario['TENSION_INDUITE_MOUVEMENT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_smfen/mot_spoke_t2_smfen_v2.FLU')

saveProject()

#! Wed Jul 22 20:55:35 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_smfen/mot_spoke_t2_smfen_v2.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Material['FB6N_MAGNET'].propertyBH=PropertyBhMagnetOneDirection(br='0.75',
                                                                mur='1.33')

Material['FB6N_MAGNET'].name='SP13_MAGNET'

endMacroTransaction()

Material['SP13_MAGNET'].propertyBH=PropertyBhMagnetOneDirection(br='0.75',
                                                                mur='1.326')


Scenario['BALAYAGE_ANGLE_INIT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_smfen/mot_spoke_t2_smfen_v2.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

Scenario['TENSION_INDUITE_MOUVEMENT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_smfen/mot_spoke_t2_smfen_v2.FLU')

saveProject()

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.03)]),
                 formula=['U(PH1)',
                          'U(PH2)',
                          'U(PH3)'])

CurveVariation2D['EVOLUTIVECURVE2D_1'].delete()
EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.01,
                                                                                 limitMax=0.03)]),
                 formula=['U(PH1)',
                          'U(PH2)',
                          'U(PH3)'])

result = SpectrumAnalysis(curve=Curve2d['EVOLUTIVECURVE2D_1'],
                 component='U(PH1)',
                 cycle=FullCycle(),
                 numberHarmonics=50,
                 computeDCComponent=NonContinue(),
                 scaleDecibel=FirstHarmonic(firstHarmonicValue=100.0),
                 nameRebuiltCurve='Extrapolated_curve',
                 nameFourierTransform='Spectrum')

saveProject()

displayIsovalues()

Scenario['600RPM_11_3A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_smfen/mot_spoke_t2_smfen_v2.FLU')

result = Scenario['600RPM_11_3A'].clone(name='600RPM_28_25A')

startMacroTransaction()
Scenario['600RPM_28_25A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                      value=28.25)
endMacroTransaction()

startMacroTransaction()
Scenario['600RPM_28_25A'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                      value=-25.0)
endMacroTransaction()

Scenario['600RPM_28_25A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_smfen/mot_spoke_t2_smfen_v2.FLU')

displayIsolines()

displayIsovalues()

displayIsolines()

displayArrows()

displayArrows()

displayIsolines()

saveProject()

#! Thu Jul 23 08:57:27 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_smfen/mot_spoke_t2_smfen_v2.FLU')

selectCurrentStep(activeScenario=Scenario['600RPM_11_3A'],
                  parameterValue=['CURRENT=11.3',
                                  'SPEED=600.0',
                                  'POS_INI=-24.0',
                                  'TIME=0.0'])

displayIsovalues()

displayIsolines()

result = Scenario['600RPM_28_25A'].clone(name='600RPM_16_95A')

startMacroTransaction()
Scenario['600RPM_16_95A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                      value=16.95)
endMacroTransaction()

saveProject()

Scenario['600RPM_16_95A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_smfen/mot_spoke_t2_smfen_v2.FLU')

selectCurrentStep(activeScenario=Scenario['600RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'SPEED=600.0',
                                  'POS_INI=-25.0',
                                  'TIME=0.0'])

lastInstance = GroupRegionFace(name='Groupspatial_1',
                regionface=[RegionFace['STATOR_IRON'],
                            RegionFace['ROTOR_IRON']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_spoke_t2_smfen\saturation_28_25A_SmFeN.png',width=1300,height=1000)
selectCurrentStep(activeScenario=Scenario['600RPM_11_3A'],
                  parameterValue=['CURRENT=11.3',
                                  'SPEED=600.0',
                                  'POS_INI=-24.0',
                                  'TIME=0.0'])

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_spoke_t2_smfen\saturation_11_3A_SmFeN.png',width=1300,height=1000)
selectCurrentStep(activeScenario=Scenario['600RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'SPEED=600.0',
                                  'POS_INI=-25.0',
                                  'TIME=0.0'])

saveProject()

