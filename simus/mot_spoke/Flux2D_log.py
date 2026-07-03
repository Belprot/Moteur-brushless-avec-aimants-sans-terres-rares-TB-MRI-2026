#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v2.FLU')

displayIsovalues()

displayArrows()

displayArrows()

selectCurrentStep(activeScenario=Scenario['BALAYAGE_ANGLE_INIT'],
                  parameterValue=['POS_INI=0.0',
                                  'CURRENT=5.65',
                                  'TIME=0.0'])

displayArrowsOnMagnet()

displayIsovalues()

displayIsovalues()

displayArrows()

displayArrows()

Scenario(name='TENSION_INDUITE_MOUVEMENT')

startMacroTransaction()

Scenario['TENSION_INDUITE_MOUVEMENT'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                                 intervals=[IntervalStepNumber(minValue=0.0,
                                                                                               maxValue=0.012,
                                                                                               stepNumber=51)]))

Scenario['TENSION_INDUITE_MOUVEMENT'].addPilot(pilot=MonoValue(parameter=VariationParameter['CURRENT'],
                                                               value=0.0))

Scenario['TENSION_INDUITE_MOUVEMENT'].addPilot(pilot=MonoValue(parameter=VariationParameter['POS_INI'],
                                                               value=-24.0))

Scenario['TENSION_INDUITE_MOUVEMENT'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                               value=1000.0))

endMacroTransaction()

Scenario['TENSION_INDUITE_MOUVEMENT'].printConfiguration(mode=-1)

Scenario['TENSION_INDUITE_MOUVEMENT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v2.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

MeshPoint['AIR'].value='1'


MeshPoint['MAGNET'].value='1'


deleteMesh()

meshDomain()

saveProject()

PointCoordinates[243,245].mesh=MeshPoint['AIR_ENCOCHE']


deleteMesh()

meshDomain()

PointCoordinates[243,245].mesh=MeshPoint['AIR_GAP']


deleteMesh()

meshDomain()

PointCoordinates[261,246].mesh=MeshPoint['AIR_GAP']


deleteMesh()

meshDomain()

saveProject()

PointCoordinates[243,261,246,245].mesh=MeshPoint['MAGNET']


saveProject()

deleteMesh()

meshDomain()

deleteMesh()

PointCoordinates[261,243,245,246].mesh=MeshPoint['AIR_GAP']


meshDomain()

saveProject()

MeshPoint['INFINITE'].value='20'


deleteMesh()

meshDomain()

saveProject()

Scenario['TENSION_INDUITE_MOUVEMENT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v2.FLU')

Line[ALL].setVisible()

saveProject()

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-24.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=1000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.012)]),
                 formula=['U(PH1)'])

startMacroTransaction()
Scenario['BALAYAGE_ANGLE_INIT_PRECIS'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                                   value=28.25)
Scenario['BALAYAGE_ANGLE_INIT_PRECIS'].name='BALAYAGE_ANGLE_INIT_PRECIS_28_25A'
endMacroTransaction()

Scenario['BALAYAGE_ANGLE_INIT_PRECIS_28_25A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v2.FLU')

saveProject()

EvolutiveCurve2D(name='EvolutiveCurve2D_2',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-6.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=28.25),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=1.0E-4)]),
                 formula=['TorqueElecMag(ROTOR)'])

Curve2d['EVOLUTIVECURVE2D_2'].visible=0

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-36.0,
                                                                                 limitMax=-6.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=28.25),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=1.0E-4)]),
                 formula=['TorqueElecMag(ROTOR)'])

saveProject()

Curve3d['EVOLUTIVECURVE3D_1'].visible=0

Curve2d['EVOLUTIVECURVE2D_1'].visible=0

selectCurrentStep(activeScenario=Scenario['TENSION_INDUITE_MOUVEMENT'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=-24.0',
                                  'SPEED=1000.0',
                                  'TIME=0.0'])

EvolutiveCurve2D(name='EvolutiveCurve2D_3',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-24.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=1000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.012)]),
                 formula=['U(PH1)'])

Curve2d['EVOLUTIVECURVE2D_3'].visible=0

EvolutiveCurve2D(name='EvolutiveCurve2D_4',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-24.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=1000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.012)]),
                 formula=['U(PH1)',
                          'U(PH2)',
                          'U(PH3)',
                          'I(PH1)',
                          'I(PH2)',
                          'I(PH3)'])

Scenario['TENSION_INDUITE_MOUVEMENT'].deleteAllResults()

startMacroTransaction()
Scenario['TENSION_INDUITE_MOUVEMENT'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                                 intervals=[IntervalStepNumber(minValue=0.0,
                                                                                               maxValue=0.018,
                                                                                               stepNumber=76)])
Scenario['TENSION_INDUITE_MOUVEMENT'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                                  value=0.0)
Scenario['TENSION_INDUITE_MOUVEMENT'].name='TENSION_INDUITE_MOUVEMENT : une periode et demi'
endMacroTransaction()

startMacroTransaction()
Scenario['TENSION_INDUITE_MOUVEMENT'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                                  value=0.0)
endMacroTransaction()

startMacroTransaction()
Scenario['TENSION_INDUITE_MOUVEMENT'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                                 intervals=[IntervalStepNumber(minValue=0.0,
                                                                                               maxValue=0.03,
                                                                                               stepNumber=76)])
Scenario['TENSION_INDUITE_MOUVEMENT'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                                  value=0.0)
Scenario['TENSION_INDUITE_MOUVEMENT'].pilots['SPEED']=MonoValue(parameter=VariationParameter['SPEED'],
                                                                value=600.0)
endMacroTransaction()

startMacroTransaction()
Scenario['TENSION_INDUITE_MOUVEMENT'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                                  value=0.0)
endMacroTransaction()

Curve2d['EVOLUTIVECURVE2D_4'].visible=0

Scenario['TENSION_INDUITE_MOUVEMENT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v2.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_5',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-24.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.03)]),
                 formula=['U(PH1)',
                          'U(PH2)',
                          'U(PH3)'])

Curve2d['EVOLUTIVECURVE2D_5'].visible=0

EvolutiveCurve2D(name='EvolutiveCurve2D_6',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-24.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.01,
                                                                                 limitMax=0.03)]),
                 formula=['U(PH1)',
                          'U(PH2)',
                          'U(PH3)'])

result = SpectrumAnalysis(curve=Curve2d['EVOLUTIVECURVE2D_6'],
                 component='U(PH1)',
                 cycle=FullCycle(),
                 numberHarmonics=50,
                 computeDCComponent=NonContinue(),
                 scaleDecibel=FirstHarmonic(firstHarmonicValue=100.0),
                 nameRebuiltCurve='Extrapolated_curve',
                 nameFourierTransform='Spectrum')

saveProject()

saveProject()

saveProject()

closeProject()

exit()
