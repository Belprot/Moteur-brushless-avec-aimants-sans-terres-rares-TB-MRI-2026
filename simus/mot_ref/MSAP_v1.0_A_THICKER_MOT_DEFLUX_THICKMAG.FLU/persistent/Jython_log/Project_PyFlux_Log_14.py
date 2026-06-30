#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\MSAP_v1\MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU\persistent\Jython_log\Project_PyFlux_Log_13.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Tue Jun 23 17:02:26 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

saveProjectAs('MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED_B.FLU')

Scenario['TEST_DEFLUX_1500RPM_16_95A'].deleteAllResults()

startMacroTransaction()
Scenario['TEST_DEFLUX_1500RPM_16_95A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                                  intervals=[IntervalStepNumber(minValue=0.0,
                                                                                                maxValue=0.008,
                                                                                                stepNumber=101)])
endMacroTransaction()

Scenario['TEST_DEFLUX_1500RPM_28_25A'].deleteAllResults()

startMacroTransaction()
Scenario['TEST_DEFLUX_1500RPM_28_25A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                                  intervals=[IntervalStepNumber(minValue=0.0,
                                                                                                maxValue=0.008,
                                                                                                stepNumber=101)])
endMacroTransaction()

Scenario['TEST_DEFLUX_2000RPM_16_95A'].deleteAllResults()

startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM_16_95A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                                  intervals=[IntervalStepNumber(minValue=0.0,
                                                                                                maxValue=0.006,
                                                                                                stepNumber=101)])
endMacroTransaction()

Scenario['TEST_DEFLUX_2000RPM_22_6A'].deleteAllResults()

Scenario['TEST_DEFLUX_2000RPM_28_25A'].deleteAllResults()

startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM_22_6A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                                 intervals=[IntervalStepNumber(minValue=0.0,
                                                                                               maxValue=0.006,
                                                                                               stepNumber=101)])
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM_28_25A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                                  intervals=[IntervalStepNumber(minValue=0.0,
                                                                                                maxValue=0.006,
                                                                                                stepNumber=101)])
endMacroTransaction()

saveProject()

result = Scenario['TEST_DEFLUX_1000RPM_11_3A'].clone(name='TEST_DEFLUX_700RPM_28_25A')

startMacroTransaction()
Scenario['TEST_DEFLUX_700RPM_28_25A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                                 intervals=[IntervalStepNumber(minValue=0.0,
                                                                                               maxValue=0.0171428,
                                                                                               stepNumber=101)])
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_700RPM_28_25A'].pilots['SPEED']=MonoValue(parameter=VariationParameter['SPEED'],
                                                                value=700.0)
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_700RPM_28_25A'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                                  value=-18.0)
endMacroTransaction()

result = Scenario['TEST_DEFLUX_700RPM_28_25A'].clone(name='TEST_DEFLUX_700RPM_22_6A')

startMacroTransaction()
Scenario['TEST_DEFLUX_700RPM_22_6A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                                 value=22.6)
endMacroTransaction()

result = Scenario['TEST_DEFLUX_700RPM_22_6A'].clone(name='TEST_DEFLUX_700RPM_16_95A')

startMacroTransaction()
Scenario['TEST_DEFLUX_700RPM_16_95A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                                  value=16.95)
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_700RPM_22_6A'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                                 value=-17.4)
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_700RPM_16_95A'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                                  value=-16.2)
endMacroTransaction()

result = Scenario['TEST_DEFLUX_700RPM_16_95A'].clone(name='TEST_DEFLUX_700RPM_11_3A')

startMacroTransaction()
Scenario['TEST_DEFLUX_700RPM_11_3A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                                 value=11.6)
Scenario['TEST_DEFLUX_700RPM_11_3A'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                                 value=-13.5)
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_700RPM_28_25A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                                  value=28.25)
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_SANS_DEFLUX_1500RPM_28_25A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                                       intervals=[IntervalStepNumber(minValue=0.0,
                                                                                                     maxValue=0.008,
                                                                                                     stepNumber=101)])
endMacroTransaction()

saveProject()

#! Tue Jun 23 17:37:55 CEST 2026 loadProject('C:/Users/meven.ricchier/Desktop/MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED_B.FLU')

EntityNames=Scenario[ALL].name

Scenario['TEST_DEFLUX_1500RPM_28_25A'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED_B.FLU')

saveProject()

Scenario['TEST_DEFLUX_1500RPM_16_95A'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED_B.FLU')

saveProject()

#! Tue Jun 23 23:29:58 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED_B.FLU')

Scenario['TEST_DEFLUX_700RPM_28_25A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED_B.FLU')

saveProject()

Scenario['TEST_DEFLUX_700RPM_22_6A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED_B.FLU')

saveProject()

Scenario['TEST_DEFLUX_700RPM_16_95A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED_B.FLU')

saveProject()

#! Wed Jun 24 08:20:10 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED_B.FLU')

Scenario['TEST_DEFLUX_700RPM_11_3A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED_B.FLU')

saveProject()

Scenario['TEST_DEFLUX_2000RPM_28_25A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED_B.FLU')

saveProject()

Scenario['TEST_DEFLUX_2000RPM_22_6A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED_B.FLU')

saveProject()

saveProject()

saveProjectAs('MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED_C.FLU')

SensorPonctual(name='Sensor_magnet_1',
               spatialFormula='B',
               coordSys=CoordSys['ROTOR'],
               uvw=['ROTOR_DIA/2+MAGNET_THICK/2', '0'],
               regionFace='MAGNET_2',
               mechanicalSet=MechanicalSet['ROTOR'])


saveProject()

VariationParameter['POS_INI'].referenceValue=-50.0


VariationParameter['POS_INI'].referenceValue=-4.0


selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_22_6A'],
                  parameterValue=['CURRENT=22.6',
                                  'POS_INI=-19.8',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_22_6A'],
                  parameterValue=['CURRENT=22.6',
                                  'POS_INI=-19.8',
                                  'SPEED=2000.0',
                                  'TIME=5.4E-4'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_22_6A'],
                  parameterValue=['CURRENT=22.6',
                                  'POS_INI=-19.8',
                                  'SPEED=2000.0',
                                  'TIME=9.6E-4'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_22_6A'],
                  parameterValue=['CURRENT=22.6',
                                  'POS_INI=-19.8',
                                  'SPEED=2000.0',
                                  'TIME=0.00162'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_22_6A'],
                  parameterValue=['CURRENT=22.6',
                                  'POS_INI=-19.8',
                                  'SPEED=2000.0',
                                  'TIME=0.00168'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_22_6A'],
                  parameterValue=['CURRENT=22.6',
                                  'POS_INI=-19.8',
                                  'SPEED=2000.0',
                                  'TIME=0.00162'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_22_6A'],
                  parameterValue=['CURRENT=22.6',
                                  'POS_INI=-19.8',
                                  'SPEED=2000.0',
                                  'TIME=0.003'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_22_6A'],
                  parameterValue=['CURRENT=22.6',
                                  'POS_INI=-19.8',
                                  'SPEED=2000.0',
                                  'TIME=0.00366'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_22_6A'],
                  parameterValue=['CURRENT=22.6',
                                  'POS_INI=-19.8',
                                  'SPEED=2000.0',
                                  'TIME=0.00522'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_22_6A'],
                  parameterValue=['CURRENT=22.6',
                                  'POS_INI=-19.8',
                                  'SPEED=2000.0',
                                  'TIME=0.0042'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_22_6A'],
                  parameterValue=['CURRENT=22.6',
                                  'POS_INI=-19.8',
                                  'SPEED=2000.0',
                                  'TIME=0.00288'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_22_6A'],
                  parameterValue=['CURRENT=22.6',
                                  'POS_INI=-19.8',
                                  'SPEED=2000.0',
                                  'TIME=0.0042'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_22_6A'],
                  parameterValue=['CURRENT=22.6',
                                  'POS_INI=-19.8',
                                  'SPEED=2000.0',
                                  'TIME=0.00462'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_22_6A'],
                  parameterValue=['CURRENT=22.6',
                                  'POS_INI=-19.8',
                                  'SPEED=2000.0',
                                  'TIME=0.00456'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_22_6A'],
                  parameterValue=['CURRENT=22.6',
                                  'POS_INI=-19.8',
                                  'SPEED=2000.0',
                                  'TIME=0.00468'])

SensorPonctual(name='SENSOR_MAGNET_2',
               spatialFormula='B',
               coordSys=CoordSys['MAGNET_1'],
               uvw=['0', '0'],
               regionFace='MAGNET_2',
               mechanicalSet=MechanicalSet['ROTOR'])


EvolutiveCurve2D(name='SENSOR_MAGNET_2_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=22.6),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-19.8),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=2000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['SENSOR_MAGNET_2'])

EvolutiveCurve2D(name='SENSOR_MAGNET_1_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=22.6),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-19.8),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=2000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['SENSOR_MAGNET_1'])

Scenario(name='TEST_DEFLUX_2000RPM_22_6A_1')

startMacroTransaction()

Scenario['TEST_DEFLUX_2000RPM_22_6A_1'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                                   intervals=[IntervalStepNumber(minValue=0.0,
                                                                                                 maxValue=0.001,
                                                                                                 stepNumber=2)]))

Scenario['TEST_DEFLUX_2000RPM_22_6A_1'].addPilot(pilot=MonoValue(parameter=VariationParameter['POS_INI'],
                                                                 value=0.0))

endMacroTransaction()

Scenario['TEST_DEFLUX_2000RPM_22_6A_1'].printConfiguration(mode=-1)

startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM_22_6A_1'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                                    value=0.0)
Scenario['TEST_DEFLUX_2000RPM_22_6A_1'].name='PLACEMENT_CAPTEUR'
endMacroTransaction()

startMacroTransaction()
Scenario['PLACEMENT_CAPTEUR'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                          value=0.0)
endMacroTransaction()

Scenario['PLACEMENT_CAPTEUR'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED_C.FLU')

selectCurrentStep(activeScenario=Scenario['PLACEMENT_CAPTEUR'],
                  parameterValue=['POS_INI=0.0',
                                  'TIME=0.0'])

SensorPonctual(name='SENSOR_MAGNET_OK',
               spatialFormula='B',
               coordSys=CoordSys['MAGNET_1'],
               uvw=['0', '0'],
               regionFace='MAGNET_1',
               mechanicalSet=MechanicalSet['ROTOR'])


saveProject()

evaluateSensors()

displayIsolines()

displayIsolines()

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_1000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-18.8',
                                  'SPEED=1000.0',
                                  'TIME=0.0'])

Curve2d['SENSOR_MAGNET_1_1'].visible=0

Curve2d['SENSOR_MAGNET_2_1'].visible=0

EvolutiveCurve2D(name='SENSOR_MAGNET_OK_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=28.25),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-18.8),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=1000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.012)]),
                 formula=['SENSOR_MAGNET_OK'])

EvolutiveCurve2D(name='SENSOR_MAGNET_2_2',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=28.25),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-18.8),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=1000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.012)]),
                 formula=['SENSOR_MAGNET_2'])

EvolutiveCurve2D(name='SENSOR_MAGNET_1_2',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=28.25),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-18.8),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=1000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.012)]),
                 formula=['SENSOR_MAGNET_1'])

displayIsovalues()

viewGeometry['MAINVIEW'].setProperties(properties=['fullDevice=true'])

viewGeometry['MAINVIEW'].setProperties(properties=['fullDevice=false'])

SensorPonctual['SENSOR_MAGNET_OK'].exportClipboard()
selectCurrentStep(activeScenario=Scenario['PLACEMENT_CAPTEUR'],
                  parameterValue=['POS_INI=0.0',
                                  'TIME=0.0'])

EvolutiveCurve2D(name='SENSOR_MAGNET_OK_2',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=0.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.001)]),
                 formula=['SENSOR_MAGNET_OK'])

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['PLACEMENT_CAPTEUR'],
                  parameterValue=['POS_INI=0.0',
                                  'TIME=0.001'])

displayIsovalues()

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_700RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-18.0',
                                  'SPEED=700.0',
                                  'TIME=0.0'])

displayIsovalues()

Curve2d['SENSOR_MAGNET_OK_2'].visible=0

displayIsovalues()

displayIsovalues()

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['PLACEMENT_CAPTEUR'],
                  parameterValue=['POS_INI=0.0',
                                  'TIME=0.0'])

displayIsovalues()

SensorPonctual(name='SENSOR_MAGNET_TEST_STAT',
               spatialFormula='B',
               coordSys=CoordSys['STATOR'],
               uvw=['ROTOR_DIA/2+MAGNET_THICK/2', '0'],
               regionFace='MAGNET_1',
               mechanicalSet=MechanicalSet['ROTOR'])


selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_700RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-18.0',
                                  'SPEED=700.0',
                                  'TIME=0.0'])

EvolutiveCurve2D(name='SENSOR_MAGNET_TEST_STAT_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=28.25),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-18.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=700.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.0171428)]),
                 formula=['SENSOR_MAGNET_TEST_STAT'])

SensorPonctual(name='SENSOR_MAGNET_TEST_STAT_1',
               spatialFormula='B',
               coordSys=CoordSys['STATOR'],
               uvw=['ROTOR_DIA/2+MAGNET_THICK/2', '0'],
               regionFace='MOBILE_AIR',
               mechanicalSet=MechanicalSet['ROTOR'])


EvolutiveCurve2D(name='SENSOR_MAGNET_TEST_STAT_1_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=28.25),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-18.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=700.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.0171428)]),
                 formula=['SENSOR_MAGNET_TEST_STAT_1'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-20.0',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

EvolutiveCurve2D(name='SENSOR_MAGNET_OK_3',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=28.25),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-20.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=2000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['SENSOR_MAGNET_OK'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-20.0',
                                  'SPEED=2000.0',
                                  'TIME=0.003'])

Face[8].color=Color['Yellow_Dark']


Face[8].color=Color['Yellow_Light']


Face[8].color=Color['Pink']


Face[8].color=Color['Orange']


Face[8].color=Color['Orange_Corail']


Face[8].color=Color['Orange_Dark']


Face[8].color=Color['Orange_Light']


Face[8].color=Color['Orange_Salmon']


Face[8].color=Color['Orange']


selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-20.0',
                                  'SPEED=2000.0',
                                  'TIME=0.003'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-20.0',
                                  'SPEED=2000.0',
                                  'TIME=0.003'])

displayIsovalues()

Curve2d['SENSOR_MAGNET_1_2'].visible=0

Curve2d['SENSOR_MAGNET_2_2'].visible=0

Curve2d['SENSOR_MAGNET_OK_1'].visible=0

Curve2d['SENSOR_MAGNET_OK_3'].visible=0

Curve2d['SENSOR_MAGNET_TEST_STAT_1'].visible=0

Curve2d['SENSOR_MAGNET_TEST_STAT_1_1'].visible=0

EvolutiveCurve2D(name='SENSOR_MAGNET_TEST_STAT_1_2',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=28.25),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-20.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=2000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['SENSOR_MAGNET_TEST_STAT_1'])

Curve2d['SENSOR_MAGNET_TEST_STAT_1_2'].visible=0

SensorPonctual['SENSOR_MAGNET_TEST_STAT'].delete()
selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-20.0',
                                  'SPEED=2000.0',
                                  'TIME=0.0054'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-20.0',
                                  'SPEED=2000.0',
                                  'TIME=0.0015'])

displayIsovalues()

displayIsovalues()

EvolutiveCurve2D(name='SENSOR_MAGNET_OK_4',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=28.25),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-20.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=2000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['SENSOR_MAGNET_OK'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_22_6A'],
                  parameterValue=['CURRENT=22.6',
                                  'POS_INI=-19.8',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

EvolutiveCurve2D(name='SENSOR_MAGNET_OK_5',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=22.6),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-19.8),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=2000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['SENSOR_MAGNET_OK'])

Curve2d['SENSOR_MAGNET_OK_5'].visible=0

Curve2d['SENSOR_MAGNET_OK_4'].visible=0

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_1000RPM_11_3A'],
                  parameterValue=['CURRENT=11.3',
                                  'POS_INI=-17.7',
                                  'SPEED=1000.0',
                                  'TIME=0.0'])

EvolutiveCurve2D(name='SENSOR_MAGNET_OK_6',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=11.3),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-17.7),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=1000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.012)]),
                 formula=['SENSOR_MAGNET_OK'])

Curve2d['SENSOR_MAGNET_OK_6'].visible=0

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_1000RPM_16_95A'],
                  parameterValue=['CURRENT=16.95',
                                  'POS_INI=-17.7',
                                  'SPEED=1000.0',
                                  'TIME=0.0'])

EvolutiveCurve2D(name='SENSOR_MAGNET_OK_7',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=16.95),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-17.7),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=1000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.012)]),
                 formula=['SENSOR_MAGNET_OK'])

Curve2d['SENSOR_MAGNET_OK_7'].visible=0

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_1000RPM_22_6A'],
                  parameterValue=['CURRENT=22.6',
                                  'POS_INI=-18.5',
                                  'SPEED=1000.0',
                                  'TIME=0.0'])

EvolutiveCurve2D(name='SENSOR_MAGNET_OK_8',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=22.6),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-18.5),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=1000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.012)]),
                 formula=['SENSOR_MAGNET_OK'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_1000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-18.8',
                                  'SPEED=1000.0',
                                  'TIME=0.0'])

EvolutiveCurve2D(name='SENSOR_MAGNET_OK_9',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=28.25),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-18.8),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=1000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.012)]),
                 formula=['SENSOR_MAGNET_OK'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_700RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-18.0',
                                  'SPEED=700.0',
                                  'TIME=0.0'])

EvolutiveCurve2D(name='SENSOR_MAGNET_OK_10',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=28.25),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-18.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=700.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.0171428)]),
                 formula=['SENSOR_MAGNET_OK'])

Curve2d['SENSOR_MAGNET_OK_8'].visible=0

Curve2d['SENSOR_MAGNET_OK_9'].visible=0

Curve2d['SENSOR_MAGNET_OK_10'].visible=0

EvolutiveCurve2D(name='SENSOR_MAGNET_OK_11',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=28.25),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-18.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=700.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.0171428)]),
                 formula=['SENSOR_MAGNET_OK'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_700RPM_22_6A'],
                  parameterValue=['CURRENT=22.6',
                                  'POS_INI=-17.4',
                                  'SPEED=700.0',
                                  'TIME=0.0'])

EvolutiveCurve2D(name='SENSOR_MAGNET_OK_12',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=22.6),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-17.4),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=700.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.0171428)]),
                 formula=['SENSOR_MAGNET_OK'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_700RPM_16_95A'],
                  parameterValue=['CURRENT=16.95',
                                  'POS_INI=-16.2',
                                  'SPEED=700.0',
                                  'TIME=0.0'])

EvolutiveCurve2D(name='SENSOR_MAGNET_OK_13',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=16.95),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-16.2),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=700.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.0171428)]),
                 formula=['SENSOR_MAGNET_OK'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_700RPM_11_3A'],
                  parameterValue=['CURRENT=11.6',
                                  'POS_INI=-13.5',
                                  'SPEED=700.0',
                                  'TIME=0.0'])

EvolutiveCurve2D(name='SENSOR_MAGNET_OK_14',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=11.6),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-13.5),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=700.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.0171428)]),
                 formula=['SENSOR_MAGNET_OK'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_1500RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.6',
                                  'SPEED=1500.0',
                                  'TIME=0.0'])

EvolutiveCurve2D(name='SENSOR_MAGNET_OK_15',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=28.25),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-19.6),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=1500.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.008)]),
                 formula=['SENSOR_MAGNET_OK'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_1500RPM_22_6A'],
                  parameterValue=['CURRENT=22.6',
                                  'POS_INI=-19.4',
                                  'SPEED=1500.0',
                                  'TIME=0.0'])

EvolutiveCurve2D(name='SENSOR_MAGNET_OK_16',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=22.6),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-19.4),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=1500.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.008)]),
                 formula=['SENSOR_MAGNET_OK'])

Curve2d['SENSOR_MAGNET_OK_12'].visible=0

Curve2d['SENSOR_MAGNET_OK_13'].visible=0

Curve2d['SENSOR_MAGNET_OK_14'].visible=0

Curve2d['SENSOR_MAGNET_OK_15'].visible=0

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_1500RPM_16_95A'],
                  parameterValue=['CURRENT=16.95',
                                  'POS_INI=-18.8',
                                  'SPEED=1500.0',
                                  'TIME=0.0'])

EvolutiveCurve2D(name='SENSOR_MAGNET_OK_17',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=16.95),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-18.8),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=1500.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.008)]),
                 formula=['SENSOR_MAGNET_OK'])

saveProject()

Scenario['TEST_DEFLUX_2000RPM_16_95A'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED_C.FLU')

saveProject()

EvolutiveCurve2D(name='SENSOR_MAGNET_OK_18',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=16.95),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-19.4),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=2000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['SENSOR_MAGNET_OK'])

