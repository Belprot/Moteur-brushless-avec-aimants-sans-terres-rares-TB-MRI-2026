#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.2.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=5.65),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-24.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.01)]),
                 formula=['TorqueElecMag(ROTOR)'])

displayIsovalues()

saveProject()

closeProject()

exit()
