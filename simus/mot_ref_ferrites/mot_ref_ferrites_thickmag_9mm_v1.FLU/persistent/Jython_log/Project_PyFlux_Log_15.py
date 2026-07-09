#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_ref_ferrites\mot_ref_ferrites_thickmag_9mm_v1.FLU\persistent\Jython_log\Project_PyFlux_Log_14.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Mon Jul 06 18:02:49 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_thickmag_9mm_v1.FLU')

displayIsovalues()

displayArrows()

displayIsovalues()

lastInstance = IsovalueSpatialGroup(name='ISOVAL_4',
                     formula='Comp(1,B)',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['MAG']])

displayArrows()

lastInstance = ArrowSpatialGroup(name='ARROWS_5',
                  forceVisibility='yes',
                  group=[Groupspatial['MAG']],
                  formula='B')

lastInstance = IsovalueSpatialGroup(name='ISOVAL_5',
                     formula='Comp(2,B)',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['MAG']])

saveProject()

saveProject()

lastInstance = GroupRegionFace(name='Groupspatial_1',
                regionface=[RegionFace['MAGNET_8']])

lastInstance = GroupRegionFace(name='GROUPSPATIAL_2',
                regionface=[RegionFace['MAGNET_8']])

startMacroTransaction()
PropIsovalues['ISOVAL_5'].formula='Comp(1,VLCS(MAGNET_1,B))'

PropIsovalues['ISOVAL_5'].group=[Groupspatial['S_MAGNET_1']]

endMacroTransaction()

PropIsovalues['ISOVAL_5'].formula='Comp(2,VLCS(MAGNET_1,B))'


saveProject()

#! Mon Jul 06 22:42:27 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_thickmag_9mm_v1.FLU')

displayArrows()

result = PropIsovalues['1_ISOVAL_DOMAIN'].type()
result = PropIsovalues['2_ISOVAL_NO_VACUUM'].type()
IsovalueSpatialGroup['1_ISOVAL_DOMAIN'].displayIsovalue()

IsovalueSpatialGroup['ISOVAL_4'].displayIsovalue()

saveProject()

#! Tue Jul 07 10:33:49 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_thickmag_9mm_v1.FLU')

IsovalueSpatialGroup['ISOVAL_5'].displayIsovalue()

displayArrows()

ArrowSpatialGroup['ARROWS_5'].displayArrow()

lastInstance = IsovalueSpatialGroup(name='MAG4',
                     formula='Comp(2,VLCS(MAGNET_4,B))',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['S_MAGNET_4']])

selectCurrentStep(activeScenario=Scenario['600RPM_0A_OMEGABASE'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=-4.0',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

startMacroTransaction()
PropIsovalues['MAG4'].formula='Comp(2,VLCS(MAGNET_2,B))'

PropIsovalues['MAG4'].group=[Groupspatial['S_MAGNET_2']]

PropIsovalues['MAG4'].name='MAG2'

endMacroTransaction()

PropIsovalues['MAG2'].group=[Groupspatial['MAG']]


lastInstance = IsovalueSpatialGroup(name='ISOVAL_6',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['MAG']])

displayArrows()

displayIsovalues()

displayArrows()

lastInstance = ArrowSpatialGroup(name='ARROWS_6',
                  forceVisibility='yes',
                  group=[Groupspatial['S_MAGNET_1']],
                  formula='Comp(2,VLCS(MAGNET_1,B))')

displayArrows()

displayIsolines()

displayArrows()

ArrowSpatialGroup['1_ARROWS_DOMAIN','2_ARROWS_NO_VACUUM','3_ARROWS_VACUUM','4_ARROWS_NO_INFINITE','ARROWS_1','ARROWS_2'].delete()
IsovalueSpatialGroup['1_ISOVAL_DOMAIN','2_ISOVAL_NO_VACUUM','3_ISOVAL_VACUUM','4_ISOVAL_NO_INFINITE','ISOVAL_1','ISOVAL_2'].delete()
ArrowSpatialGroup['ARROWS_5'].displayArrow()

lastInstance = ArrowSpatialGroup(name='ARROWS_1',
                  forceVisibility='yes',
                  group=[Groupspatial['MAG']],
                  formula='BrMagnet')

displayIsolines()

lastInstance = ArrowSpatialGroup(name='ARROWS_2',
                  forceVisibility='yes',
                  group=[Groupspatial['MAG']],
                  formula='Br')

selectCurrentStep(activeScenario=Scenario['DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.5',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

ArrowSpatialGroup['1_ARROWS_DOMAIN','2_ARROWS_NO_VACUUM','3_ARROWS_VACUUM','4_ARROWS_NO_INFINITE','ARROWS_1','ARROWS_2','ARROWS_3','ARROWS_4','ARROWS_5'].delete()
lastInstance = ArrowSpatialGroup(name='ARROWS_1',
                  forceVisibility='yes',
                  group=[Groupspatial['MAG']],
                  formula='BrMagnet')

saveProject()

#! Wed Jul 08 11:41:29 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_thickmag_9mm_v1.FLU')

displayArrows()

selectCurrentStep(activeScenario=Scenario['DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.5',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

PathArcCenterAngle(name='Path_3',
                   pathDiscretization=IntervalPathDiscretization(intervalNumber=1000),
                   regionFace='STATOR_IRON',
                   color=Color['White'],
                   visibility=Visibility['VISIBLE'],
                   coordSys=CoordSys['ROTOR'],
                   centerCoord=['0',
                                '0'],
                   angle=['-180',
                          '180'],
                   radius='ROTOR_DIA+MAGNET_THICK-0.5')


Path[4].setInvisible()

PathArcCenterAngle(name='Ext_Ext_path',
                   pathDiscretization=IntervalPathDiscretization(intervalNumber=1000),
                   color=Color['White'],
                   visibility=Visibility['VISIBLE'],
                   coordSys=CoordSys['ROTOR'],
                   centerCoord=['0',
                                '0'],
                   angle=['-180',
                          '180'],
                   radius='ROTOR_DIA/2+MAGNET_THICK-0.5')


lastInstance = CompoundPath(name='Ext_Ext_path',
             paths=[Path['EXT_EXT_PATH']],
             color=Color['Red'],
             visibility=Visibility['VISIBLE'])

cleanInvalidPaths()

saveProject()

IsovalueSpatialGroup['1_ISOVAL_DOMAIN','2_ISOVAL_NO_VACUUM','3_ISOVAL_VACUUM','4_ISOVAL_NO_INFINITE','ISOVAL_3','ISOVAL_4','ISOVAL_5','ISOVAL_6'].delete()
IsolineSpatialGroup['1_ISOLIN_DOMAIN','2_ISOLIN_NO_VACUUM','3_ISOLIN_VACUUM','4_ISOLIN_NO_INFINITE'].delete()
ArrowSpatialGroup['1_ARROWS_DOMAIN','2_ARROWS_NO_VACUUM','3_ARROWS_VACUUM','4_ARROWS_NO_INFINITE','ARROWS_1'].delete()
CurveVariation2D[ALL].delete()
saveProject()

CompoundPath['EXT_EXT_PATH'].exportClipboard()
PathArcCenterAngle(name='mid_path',
                   pathDiscretization=IntervalPathDiscretization(intervalNumber=1000),
                   color=Color['White'],
                   visibility=Visibility['VISIBLE'],
                   coordSys=CoordSys['ROTOR'],
                   centerCoord=['0',
                                '0'],
                   angle=['-180',
                          '180'],
                   radius='ROTOR_DIA/2+MAGNET_THICK/2')


lastInstance = CompoundPath(name='mid_path',
             paths=[Path['MID_PATH']],
             mechanicalSet=MechanicalSet['ROTOR'],
             color=Color['Red'],
             visibility=Visibility['VISIBLE'])

cleanInvalidPaths()

PathArcCenterAngle(name='Path_3',
                   pathDiscretization=IntervalPathDiscretization(intervalNumber=1000),
                   color=Color['White'],
                   visibility=Visibility['VISIBLE'],
                   coordSys=CoordSys['ROTOR'],
                   centerCoord=['0',
                                '0'],
                   angle=['-180',
                          '180'],
                   radius='ROTOR_DIA/2+0.5')


lastInstance = CompoundPath(name='int_int_path',
             paths=[Path['PATH_3']],
             mechanicalSet=MechanicalSet['ROTOR'],
             color=Color['Red'],
             visibility=Visibility['VISIBLE'])

cleanInvalidPaths()

displayIsovalues()

displayIsovalues()

saveProject()

SpatialCurve(name='SpatialCurve_1',
             compoundPath=CompoundPath['MID_PATH'],
             formula=['B*N'])

SpatialCurve(name='SpatialCurve_2',
             compoundPath=CompoundPath['EXT_EXT_PATH'],
             formula=['B*N'])

SpatialCurve(name='SpatialCurve_3',
             compoundPath=CompoundPath['INT_INT_PATH'],
             formula=['B*N'])

Curve2d['SPATIALCURVE_2'].visible=0

SpatialCurve(name='SpatialCurve_4',
             compoundPath=CompoundPath['MID_PATH'],
             formula=['Comp(2,B)'])

Curve2d['SPATIALCURVE_4'].visible=0

SpatialCurve(name='SpatialCurve_5',
             compoundPath=CompoundPath['EXT_EXT_PATH'],
             formula=['B*N'])

displayIsovalues()

PathArcCenterAngle(name='PATH_4',
                   pathDiscretization=IntervalPathDiscretization(intervalNumber=1000),
                   color=Color['White'],
                   visibility=Visibility['VISIBLE'],
                   coordSys=CoordSys['ROTOR'],
                   centerCoord=['0',
                                '0'],
                   angle=['-180',
                          '180'],
                   radius='ROTOR_DIA/2+MAGNET_THICK-2.5')


lastInstance = CompoundPath(name='ext_path',
             paths=[Path['PATH_4']],
             mechanicalSet=MechanicalSet['ROTOR'],
             color=Color['Red'],
             visibility=Visibility['VISIBLE'])

cleanInvalidPaths()

CompoundPath['TEST'].setInvisible()

CompoundPath['AIR_GAP_PATH'].setInvisible()

saveProject()

SpatialCurve(name='SpatialCurve_6',
             compoundPath=CompoundPath['EXT_PATH'],
             formula=['B*N'])

cleanInvalidPaths()

cleanInvalidPaths()

cleanInvalidPaths()

cleanInvalidPaths()

saveProject()

PathArcCenterAngle(name='EXXT_PATH',
                   pathDiscretization=IntervalPathDiscretization(intervalNumber=1000),
                   color=Color['White'],
                   visibility=Visibility['VISIBLE'],
                   coordSys=CoordSys['ROTOR'],
                   centerCoord=['0',
                                '0'],
                   angle=['-180',
                          '180'],
                   radius='ROTOR_DIA/2+MAGNET_THICK-0.5',
                   previousPath=Path['EXT_EXT_PATH'])


Path[5].setInvisible()

CompoundPath['EXT_EXT_PATH'].paths=[Path['EXXT_PATH']]


cleanInvalidPaths()

CompoundPath['EXT_EXT_PATH'].paths=[Path['EXXT_PATH']]


cleanInvalidPaths()

SpatialCurve(name='SpatialCurve_7',
             compoundPath=CompoundPath['AIR_GAP_PATH'],
             formula=['B*N'])

cleanInvalidPaths()

Curve2d['SPATIALCURVE_7'].visible=0

Curve2d['SPATIALCURVE_6'].visible=0

Curve2d['SPATIALCURVE_5'].visible=0

Curve2d['SPATIALCURVE_3'].visible=0

Curve2d['SPATIALCURVE_1'].visible=0

cleanInvalidPaths()

saveProject()

