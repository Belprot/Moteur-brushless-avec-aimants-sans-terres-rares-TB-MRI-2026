#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_ref_ferrites\mot_ref_ferrites_thickmag_7mm_v1.FLU\persistent\Jython_log\Project_PyFlux_Log_13.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

saveProjectAs('mot_ref_ferrites_thickmag_7mm_v1.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['MAGNET_THICK'].expression='7'


ParameterGeom['ROTOR_DIA'].expression='52'


ParameterGeom['ROTOR_DIA'].expression='55'


ParameterGeom['ROTOR_DIA'].expression='57'


ParameterGeom['ROTOR_DIA'].expression='57.5'


ParameterGeom['ROTOR_DIA'].expression='57'


saveProject()

meshDomain()

Scenario['825RPM_0A_OMEGABASE'].solve(projectName='mot_ref_ferrites_thickmag_7mm_v1.FLU')

displayIsovalues()

startMacroTransaction()
Scenario['825RPM_28_25A_OMEGABASE'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                               intervals=[IntervalStepNumber(minValue=0.0,
                                                                                             maxValue=0.0144578,
                                                                                             stepNumber=51)])
Scenario['825RPM_28_25A_OMEGABASE'].pilots['SPEED']=MonoValue(parameter=VariationParameter['SPEED'],
                                                              value=830.0)
Scenario['825RPM_28_25A_OMEGABASE'].name='830RPM_28_25A_OMEGABASE'
endMacroTransaction()

saveProject()

Scenario['830RPM_28_25A_OMEGABASE'].solve(projectName='mot_ref_ferrites_thickmag_7mm_v1.FLU')

saveProject()

#! Sun Jul 05 21:35:22 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_thickmag_7mm_v1.FLU')

selectCurrentStep(activeScenario=Scenario['825RPM_0A_OMEGABASE'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=-4.0',
                                  'SPEED=825.0',
                                  'TIME=0.0'])

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-4.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=825.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.0145454)]),
                 formula=['U(PH1)'])

result = SpectrumAnalysis(curve=Curve2d['EVOLUTIVECURVE2D_1'],
                 component='U(PH1)',
                 cycle=FullCycle(),
                 numberHarmonics=50,
                 computeDCComponent=NonContinue(),
                 scaleDecibel=FirstHarmonic(firstHarmonicValue=100.0),
                 nameRebuiltCurve='Extrapolated_curve',
                 nameFourierTransform='Spectrum')

result = Scenario['830RPM_28_25A_OMEGABASE'].clone(name='830RPM_8A_OMEGABASE')

startMacroTransaction()
Scenario['830RPM_8A_OMEGABASE'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                            value=8.0)
endMacroTransaction()

Scenario['830RPM_8A_OMEGABASE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_thickmag_7mm_v1.FLU')

selectCurrentStep(activeScenario=Scenario['830RPM_8A_OMEGABASE'],
                  parameterValue=['CURRENT=8.0',
                                  'POS_INI=-4.0',
                                  'SPEED=830.0',
                                  'TIME=0.0'])

saveProject()

