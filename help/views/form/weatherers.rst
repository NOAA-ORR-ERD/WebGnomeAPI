.. keywords
   weathering, evaporation, dispersion, emulsification

.. title:: Weathering

If the substance is specified to be an oil in the spill form, WebGNOME will automatically turn on the weathering algorithms. In order to run with weathering algorithms, the model setup also requires wind data and water properties be specified. If the setup is not complete, a "weathering invalid" notification will appear in the Weathering panel.

Individual weatherers can be toggled on/off. This is not a typical usage but may be informative for determining the net effects of individual processes. If individual weathering processes are toggled on/off the weathering will be in "manual" mode and will preserve the users on/off settings even if the oil is changed. A lock icon will appear on the panel. To revert from manual mode, click this icon.

If multiple winds are added to a model, only one will be used for weathering. This will be the first one listed in the wind panel. Making the first wind inactive will not cause the model to use the next wind for weathering. To use a different wind the original wind must be deleted. The name of the wind data being used for the weathering algorithms is displayed in the panel for reference.
