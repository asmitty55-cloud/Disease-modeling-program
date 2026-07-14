NL Agricultural Decision Support Platform

Purpose

The NL Agricultural Decision Support Platform is an open-source, weather-driven system designed to support agricultural management decisions in Newfoundland and Labrador.

The platform combines:



Weather observations

Forecast guidance

Pest and disease models

Production site information

Data-quality assessment

Field observations



to provide transparent and scientifically defensible decision support.

The platform does not make management decisions for producers. Instead, it provides the information required to make informed decisions.



Current Models

Cabbage Root Maggot (Delia radicum)

The Delia module tracks seasonal development using degree-day accumulation.

Outputs include:



Spring emergence tracking

Development status

Degree-day accumulation

Published reference thresholds

Generation timing

Observation integration

Data-quality indicators



This model helps users determine:



When emergence is beginning

When key thresholds have been reached

When scouting should be prioritized





Potato Late Blight

The Late Blight module evaluates weather favourability for disease development using both observed and forecast weather.

The system incorporates:

Observed Conditions



Hutton-style assessment

Smith-style assessment

Favourable hour assessment

Moisture and wetness assessment



Forecast Conditions

Using HRDPS forecast guidance:



Forecast Hutton-style favourability

Forecast Smith-style favourability

Forecast favourable-hour risk

Forecast wetness and moisture risk



Outputs include:



Daily favourability calendar

Forecast outlook

High-risk periods

Data-quality indicators





Key Features

Automatic Weather Station Selection

Production sites are automatically linked to the most appropriate weather station.

The system records:



Selected station

Distance to station

Candidate stations

Selection rationale



This ensures transparency and reproducibility.



Data Quality Reporting

The platform does not silently modify data.

Users can see:



Missing weather records

Temperature gapfilling activity

Weather coverage status

Forecast availability

Quality notes





Forecast Integration

Forecast weather information is incorporated where supported.

Current forecast implementation:



HRDPS

Daily risk outlook

Future favourable periods



Forecasts support planning but should not be interpreted as disease confirmation.



Field Observations

Confirmed field observations can be displayed alongside model outputs.

Examples include:



Confirmed pest presence

Confirmed crop damage

Confirmed disease occurrence



Observations supplement model outputs and provide field context.



Intended Users

Producers

Supports timing and management decisions.

Agricultural Inspectors

Supports surveillance and extension work.

Crop Specialists

Supports evidence-based recommendations.

Government

Provides a scalable framework for provincial decision support.



Core Principles

The platform is designed to be:



Transparent

Explainable

Auditable

Expandable

Open source



Users can always determine:



Which weather station was used

What forecast source was used

What assumptions were made

How a result was generated





Future Expansion

The framework can support additional modules including:



Swede Midge

Onion Maggot

Flea Beetles

Clubroot

Additional diseases

Additional forecast products

Additional production sites



without redesigning the underlying architecture.

