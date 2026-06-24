#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\MSAP_v1\MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED.FLU\persistent\Jython_log\Project_PyFlux_Log_13.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

saveProjectAs('MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED.FLU')

Scenario['TEST_SANS_DEFLUX_1500RPM_28_25A'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED.FLU')

selectCurrentStep(activeScenario=Scenario['TEST_SANS_DEFLUX_1500RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-6.0',
                                  'SPEED=1500.0',
                                  'TIME=9.0E-4'])

selectCurrentStep(activeScenario=Scenario['TEST_SANS_DEFLUX_1500RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-6.0',
                                  'SPEED=1500.0',
                                  'TIME=9.6E-4'])

saveProject()

#! Mon Jun 22 08:03:31 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED.FLU')

result = Scenario['TEST_SANS_DEFLUX_2000RPM_28_25A'].clone(name='TEST_SANS_DEFLUX_1000RPM_28_25A')

startMacroTransaction()
Scenario['TEST_SANS_DEFLUX_1000RPM_28_25A'].pilots['SPEED']=MonoValue(parameter=VariationParameter['SPEED'],
                                                                      value=1000.0)
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_SANS_DEFLUX_1000RPM_28_25A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                                       intervals=[IntervalStepNumber(minValue=0.0,
                                                                                                     maxValue=0.012,
                                                                                                     stepNumber=101)])
endMacroTransaction()

Scenario['TEST_SANS_DEFLUX_1000RPM_28_25A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED.FLU')

saveProject()

selectCurrentStep(activeScenario=Scenario['TEST_SANS_DEFLUX_1000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-6.0',
                                  'SPEED=1000.0',
                                  'TIME=9.6E-4'])

Animation(name='ANIMATION_3',
          scenario='TEST_SANS_DEFLUX_1000RPM_28_25A',
          pilot='TIME',
          pilotLimitMin=0.0,
          pilotLimitMax=0.00408,
          fixedParameters=['SPEED','POS_INI','CURRENT'],
          fixedParameterValues=[1000.0,-6.0,28.25],
          width=800,
          height=600,
          isovalues='ISOVAL_3',
          isovaluesMin=0.0,
          isovaluesMax=0.25,
          isovaluesLimitActive=1,
          isolinesLimitActive=0,
          arrowDensity=0,
          arrowsLimitActive=0,
          fps=2.0,
          stepFrequency=1,
          visible=0,
          infosDisplayTime=3,
          infosScrolling=0,
          interpolation=0,
          infosDisplay=0)

Animation['ANIMATION_3'].buildPictures()

selectCurrentStep(activeScenario=Scenario['TEST_SANS_DEFLUX_1000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-6.0',
                                  'SPEED=1000.0',
                                  'TIME=0.00192'])

result = Scenario['TEST_SANS_DEFLUX_2000RPM_28_25A'].clone(name='TEST_SANS_DEFLUX_2000RPM_22_6A')

startMacroTransaction()
Scenario['TEST_SANS_DEFLUX_2000RPM_22_6A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                                       value=22.6)
endMacroTransaction()

Scenario['TEST_SANS_DEFLUX_2000RPM_22_6A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED.FLU')

saveProject()

selectCurrentStep(activeScenario=Scenario['TEST_SANS_DEFLUX_2000RPM_22_6A'],
                  parameterValue=['CURRENT=22.6',
                                  'POS_INI=-6.0',
                                  'SPEED=2000.0',
                                  'TIME=9.0E-4'])

Scenario['TEST_DEFLUX_2000RPM_16_95A'].deleteAllResults()

startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM_16_95A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                                  intervals=[IntervalStepNumber(minValue=0.0,
                                                                                                maxValue=0.006,
                                                                                                stepNumber=101)])
endMacroTransaction()

Scenario['TEST_DEFLUX_2000RPM_22_6A'].deleteAllResults()

startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM_22_6A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                                 intervals=[IntervalStepNumber(minValue=0.0,
                                                                                               maxValue=0.006,
                                                                                               stepNumber=101)])
endMacroTransaction()

Scenario['TEST_DEFLUX_2000RPM_28_25A'].deleteAllResults()

startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM_28_25A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                                  intervals=[IntervalStepNumber(minValue=0.0,
                                                                                                maxValue=0.006,
                                                                                                stepNumber=101)])
endMacroTransaction()

saveProject()

Scenario['TEST_DEFLUX_2000RPM_16_95A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED.FLU')

saveProject()

Scenario['TEST_DEFLUX_2000RPM_22_6A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED.FLU')

saveProject()

Scenario['TEST_DEFLUX_2000RPM_28_25A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED.FLU')

saveProject()

Scenario['TEST_DEFLUX_1500RPM_28_25A'].deleteAllResults()

startMacroTransaction()
Scenario['TEST_DEFLUX_1500RPM_28_25A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                                  intervals=[IntervalStepNumber(minValue=0.0,
                                                                                                maxValue=0.008,
                                                                                                stepNumber=101)])
endMacroTransaction()

Scenario['TEST_DEFLUX_1500RPM_28_25A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED.FLU')

#! Mon Jun 22 11:42:58 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED.FLU')

Scenario['TEST_DEFLUX_1500RPM_16_95A'].deleteAllResults()

Scenario['TEST_DEFLUX_1500RPM_16_95A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED.FLU')

saveProject()

saveProject()

saveProject()

displayIsovalues()

displayIsovalues()

lastInstance = IsovalueSpatialGroup(name='ISOVAL_4',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['1_DOMAIN']])

displayIsolines()

displayIsovalues()

displayIsovalues()

displayArrows()

displayArrows()

displayIsolines()

saveProject()

saveProject()

saveProject()

result = Scenario['TEST_SANS_DEFLUX_2000RPM_28_25A'].clone(name='TEST_DEFLUX_600RPM_28_25A')

startMacroTransaction()
Scenario['TEST_DEFLUX_600RPM_28_25A'].name='TEST_SANS_DEFLUX_600RPM_28_25A'
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_SANS_DEFLUX_600RPM_28_25A'].pilots['SPEED']=MonoValue(parameter=VariationParameter['SPEED'],
                                                                     value=600.0)
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_SANS_DEFLUX_600RPM_28_25A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                                      intervals=[IntervalStepNumber(minValue=0.0,
                                                                                                    maxValue=0.02,
                                                                                                    stepNumber=101)])
endMacroTransaction()

Scenario['TEST_SANS_DEFLUX_600RPM_28_25A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED.FLU')

lastInstance = IsovalueSpatialGroup(name='ISOVAL_5',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

saveProject()

#! Mon Jun 22 15:39:49 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED.FLU')

saveProject()

#! Tue Jun 23 08:11:40 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED.FLU')

PathArcCenterAngle(name='Path_3',
                   pathDiscretization=IntervalPathDiscretization(intervalNumber=360),
                   color=Color['White'],
                   visibility=Visibility['VISIBLE'],
                   coordSys=CoordSys['ROTOR'],
                   centerCoord=['0',
                                '0'],
                   angle=['-180',
                          '180'],
                   radius='ROTOR_DIA/2+MAGNET_THICK/2')


lastInstance = CompoundPath(name='magnet',
             paths=[Path['PATH_3']],
             color=Color['Turquoise'],
             visibility=Visibility['VISIBLE'])

cleanInvalidPaths()

SpatialCurve(name='SpatialCurve_1',
             compoundPath=CompoundPath['MAGNET'],
             formula=['B*N'])

SpatialCurve(name='SpatialCurve_2',
             compoundPath=CompoundPath['AIR_GAP_PATH'],
             formula=['Abs(B*N)'])

displayIsovalues()

displayIsovalues()

saveProject()

lastInstance = SensorPredefinedMagneticFlux(name='Sensor_magnet',
                             support=ComputationSupportFacesMagneticFlux(faces=[Face[73]]))

evaluateSensors()

evaluateSensors()

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=28.25),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-6.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.02)]),
                 formula=['SENSOR_MAGNET'])

Curve2d['EVOLUTIVECURVE2D_1'].visible=0

lastInstance = IsovalueSpatialGroup(name='ISOVAL_6',
                     formula='H',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

Animation['ANIMATION_3'].visible=0

Animation['ANIMATION_2'].visible=0

EvolutiveCurve2D(name='EvolutiveCurve2D_2',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=28.25),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-6.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.02)]),
                 formula=['SENSOR_MAGNET'])

displayIsovalues()

SensorPonctual(name='SENSOR_MAGNET_1',
               spatialFormula='BrMagnet',
               uvw=['0.01096000684637682', '-0.03219299153767931'],
               regionFace='MAGNET_3',
               constraint='Face[80]',
               mechanicalSet=MechanicalSet['ROTOR'])


predefine['SENSOR_MAGNET'].delete()
evaluateSensors()

displayIsovalues()

lastInstance = IsovalueSpatialGroup(name='ISOVAL_7',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['1_DOMAIN']])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_1000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-18.8',
                                  'SPEED=1000.0',
                                  'TIME=0.0'])

displayIsovalues()

SensorPonctual['SENSOR_MAGNET_1'].delete()
SensorPonctual(name='Sensor_magnet',
               spatialFormula='B',
               coordSys=CoordSys['ROTOR'],
               uvw=['ROTOR_DIA/2+MAGNET_THICK/2', '0'],
               regionFace='MOBILE_AIR',
               mechanicalSet=MechanicalSet['ROTOR'])


evaluateSensors()

EvolutiveCurve2D(name='EvolutiveCurve2D_3',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=28.25),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-18.8),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=1000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.012)]),
                 formula=['SENSOR_MAGNET'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-20.0',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

Curve2d['EVOLUTIVECURVE2D_3'].visible=0

EvolutiveCurve2D(name='EvolutiveCurve2D_4',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=28.25),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-20.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=2000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['SENSOR_MAGNET'])

SensorPonctual(name='SENSOR_MAGNET_1',
               spatialFormula='B',
               coordSys=CoordSys['STATOR'],
               uvw=['ROTOR_DIA/2+MAGNET_THICK/2', '0'],
               regionFace='MAGNET_10',
               mechanicalSet=MechanicalSet['ROTOR'])


evaluateSensors()

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['CURRENT'],
                                                                                 limitMin=28.25,
                                                                                 limitMax=28.25),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-20.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=2000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['SENSOR_MAGNET_1'])

EvolutiveCurve2D(name='EvolutiveCurve2D_5',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=28.25),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-20.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=2000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['SENSOR_MAGNET_1',
                          'SENSOR_MAGNET'])

displayIsovalues()

Curve2d['EVOLUTIVECURVE2D_2'].visible=0

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-20.0',
                                  'SPEED=2000.0',
                                  'TIME=7.8E-4'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-20.0',
                                  'SPEED=2000.0',
                                  'TIME=0.006'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-20.0',
                                  'SPEED=2000.0',
                                  'TIME=0.00198'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-20.0',
                                  'SPEED=2000.0',
                                  'TIME=0.003'])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_8',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_1500RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.6',
                                  'SPEED=1500.0',
                                  'TIME=0.0'])

EvolutiveCurve2D(name='EvolutiveCurve2D_6',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=28.25),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-19.6),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=1500.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.008)]),
                 formula=['SENSOR_MAGNET'])

selectCurrentStep(activeScenario=Scenario['TEST_SANS_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-6.0',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

EvolutiveCurve2D(name='EvolutiveCurve2D_7',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=28.25),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-6.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=2000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['SENSOR_MAGNET'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_22_6A'],
                  parameterValue=['CURRENT=22.6',
                                  'POS_INI=-19.8',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

EvolutiveCurve2D(name='EvolutiveCurve2D_8',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=22.6),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-19.8),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=2000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['SENSOR_MAGNET'])

lastInstance = SensorOperator(name='SENSOR_MAGNET_AREA_AVERAGE',
               operator=avgOperator(),
               spatialFormula='B',
               computationSupport=surfFaceSupport(computationMethod='auto',
                                                  faces=[Face[73]]))

evaluateSensors()

EvolutiveCurve2D(name='EvolutiveCurve2D_9',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=22.6),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-19.8),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=2000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['SENSOR_MAGNET_AREA_AVERAGE'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_1000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-18.8',
                                  'SPEED=1000.0',
                                  'TIME=0.0'])

Curve2d['EVOLUTIVECURVE2D_6'].visible=0

Curve2d['EVOLUTIVECURVE2D_7'].visible=0

Curve2d['EVOLUTIVECURVE2D_8'].visible=0

Curve2d['EVOLUTIVECURVE2D_9'].visible=0

Curve2d['EVOLUTIVECURVE2D_4'].visible=0

Curve2d['EVOLUTIVECURVE2D_5'].visible=0

Curve2d['SPATIALCURVE_1'].visible=0

EvolutiveCurve2D(name='EvolutiveCurve2D_10',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=28.25),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-18.8),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=1000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.012)]),
                 formula=['SENSOR_MAGNET_AREA_AVERAGE'])

lastInstance = SensorOperator(name='SENSOR_MAGNET_AREA_DISTRIB',
               operator=distOperator(interval=[0.0,
                                               0.3]),
               spatialFormula='B',
               computationSupport=surfFaceSupport(computationMethod='auto',
                                                  faces=[Face[73]]))

evaluateSensors()

EvolutiveCurve2D(name='EvolutiveCurve2D_11',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=28.25),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-18.8),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=1000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.012)]),
                 formula=['SENSOR_MAGNET_AREA_DISTRIB'])

Curve2d['EVOLUTIVECURVE2D_11'].visible=0

lastInstance = SensorOperator(name='SENSOR_MAGNET_AREA_MINIMUM',
               operator=minOperator(),
               spatialFormula='B',
               computationSupport=surfFaceSupport(computationMethod='auto',
                                                  faces=[Face[73]]))

saveProject()

