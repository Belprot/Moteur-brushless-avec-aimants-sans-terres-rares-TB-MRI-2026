/*
 * ========================================================================================
 *
 *      File:      PhysicalParameter.groovy
 *      Date:      Mon Sep 02 08:29:41 CET 2013
 *      Version:   v 1.0
 *      Author:    CEDRAT
 *      
 *      Copyright: 2012-2013
 *      G2ELAB, ENSIEG INPG, 38402 St Martin d'Heres, FRANCE
 *      CEDRAT, 15 Chemin de Malacher - 38246 MEYLAN cedex - FRANCE
 *
 * ========================================================================================
 * ========================================================================================
 * 
 *  I - From a physical point of view
 *  ---------------------------------
 *       This class allows the user to compute an I/O parameter from:
 *
 *            2) physical parameters
 *            3) sensors
 *            4) mechanical set parameters
 *            5) circuit parameters
 *
 *  II - From an informatics point of view
 *  --------------------------------------
 *       User has to:
 *
 *            1) Compute the output
 *            ----------------------
 *               outputValue: value of the I/O parameter
 *
 *            2) From the input
 *            -----------------
 *               inputValues: values of the I/O parameter arguments
 * 
 * ========================================================================================
 */

package cad.flux.kernel.housecode.userfunction;

// Do not change thoses import packages. They are used to dynamic linkage in Flux Software
import cad.flux.kernel.housecode.userfunction.UserFunctionAPI;
import cad.flux.kernel.housecode.userfunction.UserFunction;

import java.util.HashMap;

// Add here your own imports if needed

// Class
public class PhysicalParameter extends UserFunction implements UserFunctionAPI {

   // Declare here internal parameters (optional)

   // Constructor
   public PhysicalParameter () {
   }

   // Method which has to compute outputs
   public void compute(){
      //==========================//
      //    Add your code here    //
      //==========================//
      return;
   }
 // End of compute

   // Add internal methods if needed

} // End of class
