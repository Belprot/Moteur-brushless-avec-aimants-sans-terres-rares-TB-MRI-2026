#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_smfen/mot_spoke_t2_smfen_v2.FLU')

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

closeProject()

exit()
