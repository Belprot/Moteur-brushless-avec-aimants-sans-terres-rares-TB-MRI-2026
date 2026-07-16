#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_ref_ferrites\mot_ref_ferrites_thickmag_9mm_v1.FLU\persistent\Jython_log\Project_PyFlux_Log_15.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Wed Jul 08 13:20:10 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_thickmag_9mm_v1.FLU')

displayIsovalues()

SpatialCurve(name='SpatialCurve_8',
             compoundPath=CompoundPath['EXT_EXT_PATH'],
             formula=['B*N'])

cleanInvalidPaths()

cleanInvalidPaths()

startMacroTransaction()
CompoundPath['EXT_EXT_PATH'].paths=[Path['EXXT_PATH']]

CompoundPath['EXT_EXT_PATH'].mechanicalSet=MechanicalSet['ROTOR']

endMacroTransaction()

cleanInvalidPaths()

saveProject()

Curve2d['SPATIALCURVE_8'].visible=0

SpatialCurve(name='SpatialCurve_9',
             compoundPath=CompoundPath['AIR_GAP_PATH'],
             formula=['B*N'])

SpatialCurve(name='SpatialCurve_10',
             compoundPath=CompoundPath['EXT_EXT_PATH'],
             formula=['B*N'])

Curve2d['SPATIALCURVE_9'].visible=0

selectCurrentStep(activeScenario=Scenario['826RPM_5_65A_OMEGABASE'],
                  parameterValue=['CURRENT=5.65',
                                  'POS_INI=-4.0',
                                  'SPEED=826.0',
                                  'TIME=0.0'])

Curve2d['SPATIALCURVE_10'].visible=0

SpatialCurve(name='SpatialCurve_11',
             compoundPath=CompoundPath['EXT_EXT_PATH'],
             formula=['B*N'])

SpatialCurve(name='SpatialCurve_12',
             compoundPath=CompoundPath['INT_INT_PATH'],
             formula=['B*N'])

SpatialCurve(name='SpatialCurve_13',
             compoundPath=CompoundPath['MID_PATH'],
             formula=['B*N'])

saveProject()

#! Thu Jul 09 09:19:21 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_thickmag_9mm_v1.FLU')

Scenario(name='600RPM_IMAX_SANS_DEFLUX')

startMacroTransaction()

Scenario['600RPM_IMAX_SANS_DEFLUX'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                               intervals=[IntervalStepNumber(minValue=0.0,
                                                                                             maxValue=0.001,
                                                                                             stepNumber=5)]))

Scenario['600RPM_IMAX_SANS_DEFLUX'].addPilot(pilot=MultiValues(parameter=VariationParameter['CURRENT'],
                                                               intervals=[IntervalStepValue(minValue=3.0,
                                                                                            maxValue=8.0,
                                                                                            stepValue=0.5)]))

Scenario['600RPM_IMAX_SANS_DEFLUX'].addPilot(pilot=MonoValue(parameter=VariationParameter['POS_INI'],
                                                             value=0.0))

Scenario['600RPM_IMAX_SANS_DEFLUX'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                             value=600.0))

endMacroTransaction()

Scenario['600RPM_IMAX_SANS_DEFLUX'].printConfiguration(mode=-1)

displayIsovalues()

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['MAG']])

startMacroTransaction()
Scenario['600RPM_IMAX_SANS_DEFLUX'].pilots['CURRENT']=MultiValues(parameter=VariationParameter['CURRENT'],
                                                                  intervals=[IntervalStepValue(minValue=5.0,
                                                                                               maxValue=10.0,
                                                                                               stepValue=0.5)])
Scenario['600RPM_IMAX_SANS_DEFLUX'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                                value=0.0)
endMacroTransaction()

Scenario['600RPM_IMAX_SANS_DEFLUX'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_thickmag_9mm_v1.FLU')

selectCurrentStep(activeScenario=Scenario['600RPM_IMAX_SANS_DEFLUX'],
                  parameterValue=['CURRENT=7.0',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'TIME=0.001'])

startMacroTransaction()
Scenario['600RPM_IMAX_SANS_DEFLUX'].pilots['CURRENT']=MultiValues(parameter=VariationParameter['CURRENT'],
                                                                  intervals=[IntervalStepValue(minValue=8.0,
                                                                                               maxValue=12.0,
                                                                                               stepValue=0.5)])
Scenario['600RPM_IMAX_SANS_DEFLUX'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                                value=0.0)
endMacroTransaction()

startMacroTransaction()
Scenario['600RPM_IMAX_SANS_DEFLUX'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                                value=0.0)
endMacroTransaction()

Scenario['600RPM_IMAX_SANS_DEFLUX'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_thickmag_9mm_v1.FLU')

selectCurrentStep(activeScenario=Scenario['600RPM_IMAX_SANS_DEFLUX'],
                  parameterValue=['CURRENT=11.0',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'TIME=0.001'])

selectCurrentStep(activeScenario=Scenario['600RPM_IMAX_SANS_DEFLUX'],
                  parameterValue=['CURRENT=10.5',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'TIME=0.001'])

selectCurrentStep(activeScenario=Scenario['600RPM_IMAX_SANS_DEFLUX'],
                  parameterValue=['CURRENT=10.5',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'TIME=2.5E-4'])

selectCurrentStep(activeScenario=Scenario['600RPM_IMAX_SANS_DEFLUX'],
                  parameterValue=['CURRENT=11.0',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'TIME=2.5E-4'])

startMacroTransaction()
Scenario['BALAYAGE_ANGLE_INIT'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                            value=11.3)
endMacroTransaction()

Scenario['BALAYAGE_ANGLE_INIT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_thickmag_9mm_v1.FLU')

saveProject()

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-20.0,
                                                                                 limitMax=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=11.3),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=2000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['TorqueElecMag(ROTOR)'])

result = Scenario['DEFLUX_2000RPM_28_25A'].clone(name='DEFLUX_2000RPM_11_3A')

startMacroTransaction()
Scenario['DEFLUX_2000RPM_11_3A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                             value=11.3)
Scenario['DEFLUX_2000RPM_11_3A'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                             value=-17.8)
endMacroTransaction()

Scenario['DEFLUX_2000RPM_11_3A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_thickmag_9mm_v1.FLU')

Scenario['DEFLUX_2000RPM_11_3A'].continueToSolve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_thickmag_9mm_v1.FLU',
                                                 option='IterateOnNonConvergentSteps')

saveProject()

#! Thu Jul 16 12:43:41 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_thickmag_9mm_v1.FLU')

Scenario(name='Couple_IREF_600RPM')

startMacroTransaction()

Scenario['Couple_IREF_600RPM'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                          intervals=[IntervalStepNumber(minValue=0.0,
                                                                                        maxValue=0.02,
                                                                                        stepNumber=101)]))

Scenario['Couple_IREF_600RPM'].addPilot(pilot=MonoValue(parameter=VariationParameter['CURRENT'],
                                                        value=5.65))

Scenario['Couple_IREF_600RPM'].addPilot(pilot=MonoValue(parameter=VariationParameter['POS_INI'],
                                                        value=-3.0))

Scenario['Couple_IREF_600RPM'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                        value=600.0))

endMacroTransaction()

Scenario['Couple_IREF_600RPM'].printConfiguration(mode=-1)

Scenario['COUPLE_IREF_600RPM'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_thickmag_9mm_v1.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=5.65),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-3.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.02)]),
                 formula=['TorqueElecMag(ROTOR)'])

saveProject()

