#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\MSAP_v1\MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU\persistent\Jython_log\Project_PyFlux_Log_10.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Fri Jun 19 08:07:42 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

displayIsovalues()

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.007)]),
                 formula=['TorqueElecMag(ROTOR)'])

VariationParameter['POS_INI'].referenceValue=11.0


DeleteAllResults(deletePostprocessingResults='yes')

Scenario['TEST_DEFLUX'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['POS_INI'].referenceValue=11.2


Scenario['TEST_DEFLUX'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['POS_INI'].referenceValue=11.3


Scenario['TEST_DEFLUX'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.012)]),
                 formula=['TorqueElecMag(ROTOR)'])

lastInstance = GroupRegionFace(name='Groupspatial_1',
                regionface=[RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_7'],
                            RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_8']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

Animation(name='ANIMATION_1',
          scenario='TEST_DEFLUX',
          pilot='TIME',
          pilotLimitMin=0.0,
          pilotLimitMax=0.012,
          width=800,
          height=600,
          isovalues='ISOVAL_1',
          isovaluesLimitActive=0,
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

Animation['ANIMATION_1'].buildMovie()

Animation(name='ANIMATION_2',
          scenario='TEST_DEFLUX',
          pilot='TIME',
          pilotLimitMin=0.0,
          pilotLimitMax=0.012,
          width=800,
          height=600,
          isovalues='ISOVAL_1',
          isovaluesLimitActive=0,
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

Animation['ANIMATION_2'].buildMovie()

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['CURRENT'].referenceValue=28.25


VariationParameter['POS_INI'].referenceValue=11.5


Scenario['TEST_DEFLUX'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

VariationParameter['POS_INI'].referenceValue=12.0


DeleteAllResults(deletePostprocessingResults='yes')

Scenario['TEST_DEFLUX'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['POS_INI'].referenceValue=11.9


saveProject()

Scenario['TEST_DEFLUX'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.012)]),
                 formula=['TorqueElecMag(ROTOR)'])

VariationParameter['POS_INI'].referenceValue=12.0


DeleteAllResults(deletePostprocessingResults='yes')

Scenario['TEST_DEFLUX'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['POS_INI'].referenceValue=11.8


Scenario['TEST_DEFLUX'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.012)]),
                 formula=['TorqueElecMag(ROTOR)'])

lastInstance = GroupRegionFace(name='Groupspatial_1',
                regionface=[RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_7'],
                            RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_1']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

Animation(name='ANIMATION_1',
          scenario='TEST_DEFLUX',
          pilot='TIME',
          pilotLimitMin=0.0,
          pilotLimitMax=0.012,
          width=800,
          height=600,
          isovalues='ISOVAL_1',
          isovaluesLimitActive=0,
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

Animation['ANIMATION_1'].buildMovie()

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX'],
                  parameterValue=['TIME=0.0045'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX'],
                  parameterValue=['TIME=0.0075'])

VariationParameter['SPEED'].referenceValue=1500.0


EvolutiveCurve2D(name='EvolutiveCurve2D_2',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.012)]),
                 formula=['TorqueElecMag(ROTOR)'])

VariationParameter['SPEED'].referenceValue=1000.0


DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['POS_INI'].referenceValue=10.0


Scenario['TEST_DEFLUX'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

VariationParameter['POS_INI'].referenceValue=11.0


DeleteAllResults(deletePostprocessingResults='yes')

Scenario['TEST_DEFLUX'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

VariationParameter['POS_INI'].referenceValue=12.0


VariationParameter['POS_INI'].referenceValue=11.8


DeleteAllResults(deletePostprocessingResults='yes')

Scenario['TEST_DEFLUX'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.012)]),
                 formula=['TorqueElecMag(ROTOR)'])

displayIsovalues()

lastInstance = GroupRegionFace(name='Groupspatial_1',
                regionface=[RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_7'],
                            RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_10']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

Animation(name='ANIMATION_1',
          scenario='TEST_DEFLUX',
          pilot='TIME',
          pilotLimitMin=0.0,
          pilotLimitMax=0.012,
          width=800,
          height=600,
          isovaluesLimitActive=0,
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

Animation['ANIMATION_1'].buildMovie()

displayIsovalues()

lastInstance = IsovalueSpatialGroup(name='ISOVAL_2',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

Animation(name='ANIMATION_2',
          scenario='TEST_DEFLUX',
          pilot='TIME',
          pilotLimitMin=0.0,
          pilotLimitMax=0.012,
          width=800,
          height=600,
          isovalues='ISOVAL_2',
          isovaluesLimitActive=0,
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

Animation['ANIMATION_2'].buildMovie()

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['POS_INI'].referenceValue=11.3


VariationParameter['CURRENT'].referenceValue=22.6


Scenario['TEST_DEFLUX'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.012)]),
                 formula=['TorqueElecMag(ROTOR)'])

saveProject()

displayIsovalues()

lastInstance = GroupRegionFace(name='Groupspatial_1',
                regionface=[RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_7'],
                            RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_10']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

Animation(name='ANIMATION_1',
          scenario='TEST_DEFLUX',
          pilot='TIME',
          pilotLimitMin=0.0,
          pilotLimitMax=0.012,
          width=800,
          height=600,
          isovalues='ISOVAL_1',
          isovaluesLimitActive=0,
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

Animation['ANIMATION_1'].buildMovie()

VariationParameter['SPEED'].referenceValue=1500.0


DeleteAllResults(deletePostprocessingResults='yes')

Scenario['TEST_DEFLUX'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.012)]),
                 formula=['TorqueElecMag(ROTOR)'])

VariationParameter['POS_INI'].referenceValue=12.0


DeleteAllResults(deletePostprocessingResults='yes')

Scenario['TEST_DEFLUX'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

VariationParameter['POS_INI'].referenceValue=12.6


saveProject()

DeleteAllResults(deletePostprocessingResults='yes')

Scenario['TEST_DEFLUX'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['TEST_DEFLUX'].name='TEST_DEFLUX_1000RPM'
endMacroTransaction()

result = Scenario['TEST_DEFLUX_1000RPM'].clone(name='TEST_DEFLUX_1500RPM')

startMacroTransaction()
Scenario['TEST_DEFLUX_1500RPM'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                           intervals=[IntervalStepNumber(minValue=0.0,
                                                                                         maxValue=0.008,
                                                                                         stepNumber=25)])
endMacroTransaction()

Scenario['TEST_DEFLUX_1500RPM'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.008)]),
                 formula=['TorqueElecMag(ROTOR)'])

lastInstance = GroupRegionFace(name='Groupspatial_1',
                regionface=[RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_7'],
                            RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_10']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

Animation(name='ANIMATION_1',
          scenario='TEST_DEFLUX_1500RPM',
          pilot='TIME',
          pilotLimitMin=0.0,
          pilotLimitMax=0.008,
          width=800,
          height=600,
          isovalues='ISOVAL_1',
          isovaluesLimitActive=0,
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

Animation['ANIMATION_1'].buildMovie()

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['POS_INI'].referenceValue=13.0


Scenario['TEST_DEFLUX_1500RPM'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['POS_INI'].referenceValue=12.9


Scenario['TEST_DEFLUX_1500RPM'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['POS_INI'].referenceValue=12.7


VariationParameter['POS_INI'].referenceValue=12.6


Scenario['TEST_DEFLUX_1500RPM'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

VariationParameter['CURRENT'].referenceValue=16.95


VariationParameter['POS_INI'].referenceValue=12.2


DeleteAllResults(deletePostprocessingResults='yes')

Scenario['TEST_DEFLUX_1500RPM'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

VariationParameter['POS_INI'].referenceValue=12.1


DeleteAllResults(deletePostprocessingResults='yes')

Scenario['TEST_DEFLUX_1500RPM'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.008)]),
                 formula=['TorqueElecMag(ROTOR)'])

lastInstance = GroupRegionFace(name='Groupspatial_1',
                regionface=[RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_7'],
                            RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_10']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

Animation(name='ANIMATION_1',
          scenario='TEST_DEFLUX_1500RPM',
          pilot='TIME',
          pilotLimitMin=0.0,
          pilotLimitMax=0.008,
          width=800,
          height=600,
          isovaluesLimitActive=0,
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

Animation['ANIMATION_1'].buildMovie()

displayIsovalues()

lastInstance = IsovalueSpatialGroup(name='ISOVAL_2',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

Animation(name='ANIMATION_2',
          scenario='TEST_DEFLUX_1500RPM',
          pilot='TIME',
          pilotLimitMin=0.0,
          pilotLimitMax=0.008,
          width=800,
          height=600,
          isovalues='ISOVAL_2',
          isovaluesLimitActive=0,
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

Animation['ANIMATION_2'].buildMovie()

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['CURRENT'].referenceValue=11.3


saveProject()

VariationParameter['CURRENT'].referenceValue=28.25


VariationParameter['POS_INI'].referenceValue=12.9


Scenario['TEST_DEFLUX_1500RPM'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.008)]),
                 formula=['TorqueElecMag(ROTOR)'])

lastInstance = GroupRegionFace(name='Groupspatial_1',
                regionface=[RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_7'],
                            RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_10']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

lastInstance = GroupRegionFace(name='Groupspatial_2',
                regionface=[RegionFace['MAGNET_6']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_2',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1'],
                            Groupspatial['GROUPSPATIAL_2']])

Animation(name='ANIMATION_1',
          scenario='TEST_DEFLUX_1500RPM',
          pilot='TIME',
          pilotLimitMin=0.0,
          pilotLimitMax=0.008,
          width=800,
          height=600,
          isovalues='ISOVAL_2',
          isovaluesLimitActive=0,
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

Animation['ANIMATION_1'].buildMovie()

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['SPEED'].referenceValue=2000.0


saveProject()

result = Scenario['TEST_DEFLUX_1500RPM'].clone(name='TEST_DEFLUX_2000RPM')

startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                           intervals=[IntervalStepNumber(minValue=0.0,
                                                                                         maxValue=0.006,
                                                                                         stepNumber=25)])
endMacroTransaction()

VariationParameter['POS_INI'].referenceValue=13.5


Scenario['TEST_DEFLUX_2000RPM'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

lastInstance = GroupRegionFace(name='Groupspatial_1',
                regionface=[RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_7'],
                            RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_6']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['TorqueElecMag(ROTOR)'])

Animation(name='ANIMATION_1',
          scenario='TEST_DEFLUX_2000RPM',
          pilot='TIME',
          pilotLimitMin=0.0,
          pilotLimitMax=0.006,
          width=800,
          height=600,
          isovalues='ISOVAL_1',
          isovaluesLimitActive=0,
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

Animation['ANIMATION_1'].buildMovie()

VariationParameter['CURRENT'].referenceValue=22.6


VariationParameter['POS_INI'].referenceValue=13.2


saveProject()

DeleteAllResults(deletePostprocessingResults='yes')

Scenario['TEST_DEFLUX_2000RPM'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

displayArrows()

lastInstance = GroupRegionFace(name='Groupspatial_1',
                regionface=[RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_7'],
                            RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_9']])

lastInstance = ArrowSpatialGroup(name='ARROWS_1',
                  forceVisibility='yes',
                  group=[Groupspatial['GROUPSPATIAL_1']],
                  formula='B')

displayIsovalues()

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM'],
                  parameterValue=['TIME=0.0035'])

displayIsovalues()

displayIsolines()

displayIsolines()

displayIsovalues()

displayArrows()

displayIsovalues()

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['TorqueElecMag(ROTOR)'])

Animation(name='ANIMATION_1',
          scenario='TEST_DEFLUX_2000RPM',
          pilot='TIME',
          pilotLimitMin=0.0,
          pilotLimitMax=0.006,
          width=800,
          height=600,
          isovalues='ISOVAL_1',
          isovaluesLimitActive=0,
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

Animation['ANIMATION_1'].buildMovie()

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['CURRENT'].referenceValue=28.25


startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                           intervals=[IntervalStepNumber(minValue=0.0,
                                                                                         maxValue=0.006,
                                                                                         stepNumber=51)])
endMacroTransaction()

VariationParameter['POS_INI'].referenceValue=13.5


Scenario['TEST_DEFLUX_2000RPM'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

lastInstance = GroupRegionFace(name='Groupspatial_1',
                regionface=[RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_7'],
                            RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_9']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM'],
                  parameterValue=['TIME=1.2E-4'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM'],
                  parameterValue=['TIME=2.4E-4'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM'],
                  parameterValue=['TIME=6.0E-4'])

displayIsolines()

displayIsolines()

displayIsolines()

displayIsolines()

displayArrows()

VariationParameter['POS_INI'].referenceValue=-4.0


Animation(name='ANIMATION_1',
          scenario='TEST_DEFLUX_2000RPM',
          pilot='TIME',
          pilotLimitMin=0.0,
          pilotLimitMax=0.006,
          width=800,
          height=600,
          isovalues='ISOVAL_1',
          isovaluesLimitActive=0,
          isolinesLimitActive=0,
          arrows='4_ARROWS_NO_INFINITE',
          arrowDensity=6,
          arrowsLimitActive=0,
          fps=2.0,
          stepFrequency=1,
          visible=0,
          infosDisplayTime=3,
          infosScrolling=0,
          interpolation=0,
          infosDisplay=0)

Animation['ANIMATION_1'].buildPictures()

DeleteAllResults(deletePostprocessingResults='yes')

Scenario['TEST_DEFLUX_2000RPM'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

lastInstance = GroupRegionFace(name='Groupspatial_1',
                regionface=[RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_7'],
                            RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_2']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

displayArrows()

displayArrows()

saveProject()

