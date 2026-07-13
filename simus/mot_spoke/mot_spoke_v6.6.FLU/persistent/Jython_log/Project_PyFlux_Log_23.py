#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_spoke\mot_spoke_v6.5.3.FLU\persistent\Jython_log\Project_PyFlux_Log_22.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

saveProjectAs('mot_spoke_v6.5.3.FLU')

startMacroTransaction()
PointCoordinates[271,273,276,275,284,285,278,272,265,264,274,270,241,268,244].color=Color['Pink_Dark']

PointCoordinates[271,273,276,275,284,285,278,272,265,264,274,270,241,268,244].mesh=MeshPoint['MAGNET']

endMacroTransaction()

saveProject()

buildFaces()

result = FaceAutomatic[67,7,64,68,69,66,70,65].propagate(transformation=Transf['TRS_ROTOR_2'],
          repetitionNumber=9,
          buildingOption='FacesWithMeshGenerator',
          regionPropagation='None')

buildFaces()

FaceAutomatic[146,90,101,102,91,103,92,104,95,105,96,106,97,107,98,108,99,68,64,100,89,137,119,110,127,136,118,109,70,65,66,69,135,144,126,117,134,143,125,116,133,124,142,115,132,141,123,131,114,122,140,113,130,139,121,112,129,138,120,111,128,145].region=RegionFace['MOBILE_AIR']


FaceAutomatic[83,82,81,80,7,88,87,86,85,84].region=RegionFace['ROTOR_IRON']


Face[67].region=RegionFace['MAGNET_1']


Face[79].region=RegionFace['MAGNET_2']


Face[78].region=RegionFace['MAGNET_3']


Face[77].region=RegionFace['MAGNET_4']


Face[76].region=RegionFace['MAGNET_5']


Face[75].region=RegionFace['MAGNET_6']


Face[74].region=RegionFace['MAGNET_7']


Face[73].region=RegionFace['MAGNET_8']


Face[72].region=RegionFace['MAGNET_9']


Face[71].region=RegionFace['MAGNET_10']


saveProject()

saveProject()

meshDomain()

Scenario['600RPM_11_3A'].solve(projectName='mot_spoke_v6.5.3.FLU')

displayIsovalues()

displayIsolines()

displayIsovalues()

displayIsolines()

displayIsovalues()

displayIsovalues()

saveProject()

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['RL4'].expression='17'


ParameterGeom['RL4'].expression='18'


ParameterGeom['R_D_I'].expression='10'


ParameterGeom['R_D_I'].expression='20'


ParameterGeom['RE1'].expression='4'


ParameterGeom['RE2'].expression='7'


ParameterGeom['RE2'].expression='6'


ParameterGeom['RE2'].expression='7'


ParameterGeom['RE3'].expression='7'


ParameterGeom['RL2'].expression='0.25'


ParameterGeom['RL1'].expression='1.5'


ParameterGeom['RE1'].expression='5'


ParameterGeom['RE1'].expression='6'


ParameterGeom['RFB2'].expression='6'


ParameterGeom['RFB2'].expression='8'


ParameterGeom['ANG_FB'].expression='25'


meshDomain()

Scenario['600RPM_11_3A'].solve(projectName='mot_spoke_v6.5.3.FLU')

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['600RPM_11_3A'],
                  parameterValue=['CURRENT=11.3',
                                  'SPEED=600.0',
                                  'POS_INI=-24.0',
                                  'TIME=0.0'])

displayIsolines()

displayIsolines()

displayIsovalues()

displayIsovalues()

displayIsovalues()

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['RFB2'].expression='7'


ParameterGeom['RFB1'].expression='2.5'


ParameterGeom['RE1'].expression='3'


ParameterGeom['RE1'].expression='4'


ParameterGeom['RE1'].expression='2'


saveProject()

meshDomain()

Scenario['600RPM_11_3A'].solve(projectName='mot_spoke_v6.5.3.FLU')

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['600RPM_11_3A'],
                  parameterValue=['CURRENT=11.3',
                                  'SPEED=600.0',
                                  'POS_INI=-24.0',
                                  'TIME=0.0'])

displayIsovalues()

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['600RPM_11_3A'],
                  parameterValue=['CURRENT=11.3',
                                  'SPEED=600.0',
                                  'POS_INI=-24.0',
                                  'TIME=0.001'])

displayIsovalues()

displayIsolines()

displayIsolines()

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

TransfRotation3AnglesPivotCoord['TRS_ROTOR_2'].deleteForce()
FaceAutomatic[70,64,7,68,67,69].delete()
FaceAutomatic[65].delete()
FaceAutomatic[66].delete()
LineSegment[279].delete()
LineSegment[280].delete()
lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_O/2-0.2',
                      'Atan2d(RE1/2,R_D_O/2)'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_O/2-0.2',
                      '-Atan2d(RE1/2,R_D_O/2)'],
                 nature=Nature['STANDARD'])

Point[286].uvw=['R_D_O/2-0.3',
                'Atan2d(RE1/2,R_D_O/2)',
                '0']


Point[287].uvw=['R_D_O/2-0.3',
                '-Atan2d(RE1/2,R_D_O/2)',
                '0']


lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[286],
                      Point[243]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[287],
                      Point[245]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[262],
                      Point[286]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[263],
                      Point[287]],
            nature=Nature['STANDARD'])

Point[286].uvw=['R_D_O/2-0.4',
                'Atan2d(RE1/2,R_D_O/2)',
                '0']


Point[287].uvw=['R_D_O/2-0.4',
                '-Atan2d(RE1/2,R_D_O/2)',
                '0']


ParameterGeom['RL4'].expression='16'


ParameterGeom['RL1'].expression='2.5'


saveProject()

buildFaces()

PointCoordinates[286,287].mesh=MeshPoint['MAGNET']


PointCoordinates[286,287].color=Color['Pink_Dark']


saveProject()

Point[286].uvw=['R_D_O/2-0.5',
                'Atan2d(RE1/2,R_D_O/2)',
                '0']


Point[287].uvw=['R_D_O/2-0.5',
                '-Atan2d(RE1/2,R_D_O/2)',
                '0']


result = FaceAutomatic[67,7,64,68,70,65,69,66].propagate(transformation=Transf['TRS_ROTOR_3'],
          repetitionNumber=9,
          buildingOption='FacesWithMeshGenerator',
          regionPropagation='None')

buildFaces()

FaceAutomatic[146,90,102,91,92,104,95,105,96,106,97,107,98,108,99,68,100,89,101,129,110,111,130,112,131,113,132,114,133,115,134,116,135,69,117,70,127,109,128,119,137,138,120,139,121,140,122,141,123,142,124,143,125,144,126,66,65,136,118,145,103,64].region=RegionFace['MOBILE_AIR']


FaceAutomatic[83,82,81,80,7,88,87,86,85,84].region=RegionFace['ROTOR_IRON']


Face[67].region=RegionFace['MAGNET_1']


Face[79].region=RegionFace['MAGNET_2']


Face[78].region=RegionFace['MAGNET_3']


Face[77].region=RegionFace['MAGNET_4']


Face[76].region=RegionFace['MAGNET_5']


Face[75].region=RegionFace['MAGNET_6']


Face[74].region=RegionFace['MAGNET_7']


Face[73].region=RegionFace['MAGNET_8']


Face[72].region=RegionFace['MAGNET_9']


Face[71].region=RegionFace['MAGNET_10']


saveProject()

meshDomain()

Scenario['600RPM_11_3A'].solve(projectName='mot_spoke_v6.5.3.FLU')

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['600RPM_11_3A'],
                  parameterValue=['CURRENT=11.3',
                                  'SPEED=600.0',
                                  'POS_INI=-24.0',
                                  'TIME=0.0'])

displayIsolines()

displayIsovalues()

displayArrows()

displayIsolines()

DeleteAllResults(deletePostprocessingResults='yes')

result = PointCoordinates[271].computePointDistance(point=[Point[425]])

deleteMesh()

ParameterGeom['RL4'].expression='17'


ParameterGeom['RL4'].expression='18'


ParameterGeom['RL3'].expression='1.5'


ParameterGeom['RE4'].expression='1.5'


ParameterGeom['ANG_FB'].expression='20'


ParameterGeom['ANG_FB'].expression='25'


ParameterGeom['RFB2'].expression='6'


ParameterGeom['RFB2'].expression='5'


ParameterGeom['ANG_FB'].expression='30'


ParameterGeom['ANG_FB'].expression='35'


ParameterGeom['ANG_FB'].expression='40'


ParameterGeom['ANG_FB'].expression='45'


saveProject()

meshDomain()

result = Scenario['600RPM_11_3A'].clone(name='OPTI_FLUX_BAR')

startMacroTransaction()
Scenario['OPTI_FLUX_BAR'].addPilot(pilot=MultiValues(parameter=VariationParameter['ANG_FB'],
                                                     intervals=[IntervalStepValue(minValue=5.0,
                                                                                  maxValue=50.0,
                                                                                  stepValue=5.0)]))
Scenario['OPTI_FLUX_BAR'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                     intervals=[IntervalStepNumber(minValue=0.0,
                                                                                   maxValue=0.001,
                                                                                   stepNumber=2)])
endMacroTransaction()

Scenario['OPTI_FLUX_BAR'].solve(projectName='mot_spoke_v6.5.3.FLU')

displayIsovalues()

viewGeometry['MAINVIEW'].setProperties(properties=['Result/Isovalues/MinValue=',
                                                   'Result/Isovalues/ColorPalette/nbColors=28',
                                                   'Result/Isovalues/MaxValue=0.15'])

selectCurrentStep(activeScenario=Scenario['OPTI_FLUX_BAR'],
                  parameterValue=['ANG_FB=25.0',
                                  'CURRENT=11.3',
                                  'SPEED=600.0',
                                  'POS_INI=-24.0',
                                  'TIME=0.001'])

selectCurrentStep(activeScenario=Scenario['OPTI_FLUX_BAR'],
                  parameterValue=['ANG_FB=5.0',
                                  'CURRENT=11.3',
                                  'SPEED=600.0',
                                  'POS_INI=-24.0',
                                  'TIME=0.001'])

selectCurrentStep(activeScenario=Scenario['OPTI_FLUX_BAR'],
                  parameterValue=['ANG_FB=50.0',
                                  'CURRENT=11.3',
                                  'SPEED=600.0',
                                  'POS_INI=-24.0',
                                  'TIME=0.001'])

displayIsolines()

selectCurrentStep(activeScenario=Scenario['OPTI_FLUX_BAR'],
                  parameterValue=['ANG_FB=5.0',
                                  'CURRENT=11.3',
                                  'SPEED=600.0',
                                  'POS_INI=-24.0',
                                  'TIME=0.001'])

displayIsovalues()

displayIsolines()

displayIsovalues()

displayIsolines()

displayArrows()

displayIsovalues()

displayIsolines()

selectCurrentStep(activeScenario=Scenario['OPTI_FLUX_BAR'],
                  parameterValue=['ANG_FB=10.0',
                                  'CURRENT=11.3',
                                  'SPEED=600.0',
                                  'POS_INI=-24.0',
                                  'TIME=0.001'])

displayIsovalues()

displayArrows()

displayIsolines()

Scenario['FLUX_BARRIER'].delete()
result = Scenario['OPTI_FLUX_BAR'].clone(name='OPTI_TROU_ENTREFERE')

startMacroTransaction()
Scenario['OPTI_TROU_ENTREFERE'].pilots['ANG_FB']=MonoValue(parameter=VariationParameter['ANG_FB'],
                                                           value=25.0)
endMacroTransaction()

startMacroTransaction()
Scenario['OPTI_TROU_ENTREFERE'].addPilot(pilot=MultiValues(parameter=VariationParameter['RE1'],
                                                           intervals=[IntervalStepValue(minValue=1.0,
                                                                                        maxValue=6.0,
                                                                                        stepValue=1.0)]))
endMacroTransaction()

Scenario['OPTI_TROU_ENTREFERE'].solve(projectName='mot_spoke_v6.5.3.FLU')

displayIsolines()

displayIsovalues()

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['OPTI_TROU_ENTREFERE'],
                  parameterValue=['ANG_FB=25.0',
                                  'RE1=5.0',
                                  'CURRENT=11.3',
                                  'SPEED=600.0',
                                  'POS_INI=-24.0',
                                  'TIME=0.001'])

selectCurrentStep(activeScenario=Scenario['OPTI_TROU_ENTREFERE'],
                  parameterValue=['ANG_FB=25.0',
                                  'RE1=4.0',
                                  'CURRENT=11.3',
                                  'SPEED=600.0',
                                  'POS_INI=-24.0',
                                  'TIME=0.001'])

selectCurrentStep(activeScenario=Scenario['OPTI_TROU_ENTREFERE'],
                  parameterValue=['ANG_FB=25.0',
                                  'RE1=3.0',
                                  'CURRENT=11.3',
                                  'SPEED=600.0',
                                  'POS_INI=-24.0',
                                  'TIME=0.001'])

selectCurrentStep(activeScenario=Scenario['OPTI_TROU_ENTREFERE'],
                  parameterValue=['ANG_FB=25.0',
                                  'RE1=2.0',
                                  'CURRENT=11.3',
                                  'SPEED=600.0',
                                  'POS_INI=-24.0',
                                  'TIME=0.001'])

selectCurrentStep(activeScenario=Scenario['OPTI_TROU_ENTREFERE'],
                  parameterValue=['ANG_FB=25.0',
                                  'RE1=1.0',
                                  'CURRENT=11.3',
                                  'SPEED=600.0',
                                  'POS_INI=-24.0',
                                  'TIME=0.001'])

