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

