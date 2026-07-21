#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_spoke\mot_spoke_v6.8_demag_analysis.FLU\persistent\Jython_log\Project_PyFlux_Log_30.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Tue Jul 21 17:18:39 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.8_demag_analysis.FLU')

selectCurrentStep(activeScenario=Scenario['603RPM_5_65A'],
                  parameterValue=['CURRENT=5.65',
                                  'SPEED=603.0',
                                  'POS_INI=-24.0',
                                  'TIME=0.0'])

SpatialCurve(name='SpatialCurve_22',
             compoundPath=CompoundPath['DEMAG1'],
             formula=['B*T'])

SpatialCurve(name='SpatialCurve_23',
             compoundPath=CompoundPath['DEMAG2'],
             formula=['B*T'])

SpatialCurve(name='SpatialCurve_24',
             compoundPath=CompoundPath['DEMAG3'],
             formula=['B*T'])

SpatialCurve(name='SpatialCurve_25',
             compoundPath=CompoundPath['DEMAG4'],
             formula=['B*T'])

SpatialCurve(name='SpatialCurve_26',
             compoundPath=CompoundPath['DEMAG5'],
             formula=['B*T'])

Curve2d['SPATIALCURVE_22'].visible=0

Curve2d['SPATIALCURVE_23'].visible=0

Curve2d['SPATIALCURVE_24'].visible=0

Curve2d['SPATIALCURVE_25'].visible=0

Curve2d['SPATIALCURVE_26'].visible=0

selectCurrentStep(activeScenario=Scenario['387RPM_11_3A'],
                  parameterValue=['CURRENT=11.3',
                                  'SPEED=387.0',
                                  'POS_INI=-25.0',
                                  'TIME=0.0'])

SpatialCurve(name='SpatialCurve_27',
             compoundPath=CompoundPath['DEMAG1'],
             formula=['B*T'])

SpatialCurve(name='SpatialCurve_28',
             compoundPath=CompoundPath['DEMAG2'],
             formula=['B*T'])

SpatialCurve(name='SpatialCurve_29',
             compoundPath=CompoundPath['DEMAG3'],
             formula=['B*T'])

SpatialCurve(name='SpatialCurve_30',
             compoundPath=CompoundPath['DEMAG4'],
             formula=['B*T'])

SpatialCurve(name='SpatialCurve_31',
             compoundPath=CompoundPath['DEMAG5'],
             formula=['B*T'])

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['603RPM_5_65A'],
                  parameterValue=['CURRENT=5.65',
                                  'SPEED=603.0',
                                  'POS_INI=-24.0',
                                  'TIME=0.0'])

saveProject()

