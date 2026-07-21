#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_spoke\mot_spoke_v6.5.3.FLU\persistent\Jython_log\Project_PyFlux_Log_27.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Tue Jul 21 11:35:18 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

selectCurrentStep(activeScenario=Scenario['DEFLUX_2000RPM_5AMM2'],
                  parameterValue=['CURRENT=5.65',
                                  'POS_INI=-36.0',
                                  'TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM'],
                  parameterValue=['CURRENT=11.3',
                                  'POS_INI=-38.0',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

cleanInvalidPaths()

displayArrows()

displayArrows()

lastInstance = IsovalueSpatialGroup(name='ISOVAL_5',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['1_DOMAIN']])

cleanInvalidPaths()

selectCurrentStep(activeScenario=Scenario['632RPM_5_65A'],
                  parameterValue=['CURRENT=5.65',
                                  'SPEED=632.0',
                                  'POS_INI=-24.0',
                                  'TIME=0.0'])

SpatialCurve(name='SpatialCurve_13',
             compoundPath=CompoundPath['DEMAG1'],
             formula=['B*T'])

SpatialCurve(name='SpatialCurve_14',
             compoundPath=CompoundPath['DEMAG2'],
             formula=['B*T'])

SpatialCurve(name='SpatialCurve_15',
             compoundPath=CompoundPath['DEMAG3'],
             formula=['B*T'])

SpatialCurve(name='SpatialCurve_16',
             compoundPath=CompoundPath['DEMAG4'],
             formula=['B*T'])

SpatialCurve(name='SpatialCurve_17',
             compoundPath=CompoundPath['DEMAG5'],
             formula=['B*T'])

saveProject()

saveProject()

selectCurrentStep(activeScenario=Scenario['391RPM_11_3A'],
                  parameterValue=['CURRENT=11.3',
                                  'SPEED=391.0',
                                  'POS_INI=-25.0',
                                  'TIME=0.0'])

Curve2d['SPATIALCURVE_12'].visible=0

Curve2d['SPATIALCURVE_13'].visible=0

Curve2d['SPATIALCURVE_14'].visible=0

Curve2d['SPATIALCURVE_15'].visible=0

Curve2d['SPATIALCURVE_16'].visible=0

Curve2d['SPATIALCURVE_17'].visible=0

SpatialCurve(name='SpatialCurve_18',
             compoundPath=CompoundPath['DEMAG1'],
             formula=['B*T'])

SpatialCurve(name='SpatialCurve_19',
             compoundPath=CompoundPath['DEMAG2'],
             formula=['B*T'])

SpatialCurve(name='SpatialCurve_20',
             compoundPath=CompoundPath['DEMAG3'],
             formula=['B*T'])

SpatialCurve(name='SpatialCurve_21',
             compoundPath=CompoundPath['DEMAG4'],
             formula=['B*T'])

SpatialCurve(name='SpatialCurve_22',
             compoundPath=CompoundPath['DEMAG5'],
             formula=['B*T'])

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['632RPM_5_65A'],
                  parameterValue=['CURRENT=5.65',
                                  'SPEED=632.0',
                                  'POS_INI=-24.0',
                                  'TIME=0.0'])

saveProject()

