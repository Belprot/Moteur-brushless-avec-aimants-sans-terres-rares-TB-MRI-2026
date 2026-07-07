#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_thickmag_9mm_v1.FLU')

displayArrows()

result = PropIsovalues['1_ISOVAL_DOMAIN'].type()
result = PropIsovalues['2_ISOVAL_NO_VACUUM'].type()
IsovalueSpatialGroup['1_ISOVAL_DOMAIN'].displayIsovalue()

IsovalueSpatialGroup['ISOVAL_4'].displayIsovalue()

saveProject()

closeProject()

exit()
