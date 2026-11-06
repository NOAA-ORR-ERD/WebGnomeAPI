.. keywords
   disperse, dispersant

.. title:: Specifying Dispersant Applications

Dispersant chemicals are a way to treat big spills that have spread over a large area. Dispersants reduce the surface tension between oil and water and therefore contribute to the dispersion of the surface oil as small droplets in the water column. Dispersion occurs naturally but is greatly enhanced by the addition of dispersing chemicals.

This response tool removes oil from the simulation as determined by the parameters entered here. It does not
calculate the amount removed using a scientific dispersant algorithm, but uses the **Dispersant Efficiency**, **Percent Sprayed** and application **Duration** to calculate an oil removal rate over that time. For example, if percent sprayed is set at 100% and efficiency is 50%, half of the oil present on the water surface at the **Time of Dispersant Application** will be removed through chemical dispersion over the duration specified.

Currently, the model removes chemically dispersed mass equally from all Lagrangian elements tagged as on the water surface (i.e., not only from particles in a specific geographic region, and not from elements labeled as beached). Note that this removal process is independent from other weathering processes that remove oil from the surface (for instance, evaporation or dispersion). Therefore it is possible that the values specified here could result in a removal amount that is larger than available surface oil at some point during the dispersant duration -- in that case the amount removed will be reduced to the amount available at the time.

