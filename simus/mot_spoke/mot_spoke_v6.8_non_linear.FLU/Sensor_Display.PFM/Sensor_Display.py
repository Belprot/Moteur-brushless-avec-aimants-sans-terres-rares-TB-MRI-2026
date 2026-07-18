#! Flux3D 12.3
#! Flux2D 12.3
#! FluxSkewed 1.3

# Goal : This macro displays points for ponctual sensors

# Author  : SG
# Date    : November 2018
# Version : Flux 2018.1 

"""@param sensor_list          Sensor      1 ? None      Select sensors to be displayed"""


def Sensor_Display(sensor_list):
     #putBatchMode()
     try:
          lastInstance = CoordSysCartesian(name='GLOBAL',
                       parentCoordSys=GlobalUnits(lengthUnit=LengthUnit['METER'],
                                                  angleUnit=AngleUnit['DEGREE']),
                       origin=['0',
                               '0',
                               '0'],
                       rotationAngles=RotationAngles(angleZ='0'),
                       visibility=Visibility['VISIBLE'])
     except:
          print 'CS already existing'
     for sensor in sensor_list:
          x=sensor.uvw[0]
          y=sensor.uvw[1]
          try :
             z=sensor.uvw[2]
          except:
             z='0.'
          fichier = open("sensor.DEX", "w")
          fichier.write("# NAME = A : A\n NB_POINT = 1 #\n"+x+" "+y+" "+z)
          fichier.close()
          #add coordinate system with  except
          
          #add import with colors
          try:
               MultipointSupport[sensor.name].delete()
          except:
               print sensor.name+' not existing'
          MultipointSupportImportingCoordinates(multipointSupportName=sensor.name,
                                           file=coordinatesImportDexFluxFile(coordinatesFileName='sensor.DEX'),
                                           lengthUnit=LengthUnit['METER'],
                                           mechanicalSetDependency=MultipointSupportWithoutMechanicalSet(),
                                           multipointSupportColor=Color['Red'],
                                           multipointSupportVisibility=Visibility['VISIBLE'],
                                           coordSys=CoordSys['GLOBAL'])
     #resetBatchMode()
     viewGeometry['MAINVIEW'].setProperties(properties=['Display/SupportMultiPt=true'])
