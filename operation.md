NL Agricultural Decision Support Platform

Operational Overview

The platform follows the workflow:



Weather Data

↓

Validation

↓

Gapfill / Corrections

↓

Model Processing

↓

Forecast Integration

↓

API Output

↓

Web Application



Daily Operating Procedure

1\. Retrieve Weather Data

Weather observations are collected from the supported weather station network.

The platform evaluates:



Availability

Completeness

Data quality

Station suitability





2\. Validate Data

Before modelling begins, weather information is checked for:



Missing records

Invalid values

Coverage gaps

Timestamp consistency





3\. Apply Temperature Corrections

Where required, temperature values may be estimated using approved gapfill methods.

The system records:



Number of values filled

Method used

Remaining missing values



Only temperature may be estimated.

The platform deliberately does not fabricate:



Relative humidity

Dew point

Precipitation

Weather descriptions

Disease observations





4\. Process Agricultural Models

Current models include:

Delia radicum (Cabbage Root Maggot)

Provides:



Spring emergence tracking

Degree-day accumulation

Generation timing assessment

Development-stage monitoring

Observation integration



Potato Late Blight

Provides:



Hutton-style assessment

Smith-style assessment

Favourable-hour assessment

Wetness and moisture assessment

Forecast favourability outlook





5\. Integrate Forecast Guidance

Where available, forecast products are incorporated into supported models.

Current implementation includes:



HRDPS forecast guidance

Future favourability assessment

Identification of high-risk windows



Forecasts are advisory and should not be interpreted as disease confirmation.



6\. Generate Decision Support Outputs

Model outputs include:



Current status

Risk interpretation

Forecast outlook

Weather source information

Data-quality indicators

Field observations

Supporting metrics





Weather Station Selection

Production sites are automatically matched to the most appropriate weather source.

The platform evaluates:



Distance

Eligibility

Coverage quality

Available observations



Selection information is exposed to users for transparency.



Data Quality Framework

A major feature of the platform is transparency.

The system reports:



Weather coverage

Data-quality concerns

Gapfill activities

Forecast availability

Selected weather source



Users can determine how outputs were generated and what information was used.



Forecast Framework

Forecast information is intended to answer:



What is likely to happen next?



Current outputs include:



Forecast favourability

Potential risk windows

High-favourability periods

Supporting forecast metrics



Forecasts supplement, but do not replace:



Scouting

Field observations

Professional judgment





Field Observations

Confirmed field observations can be incorporated into model outputs.

Examples include:



Pest detections

Crop damage

Disease observations



Observations provide field context and improve situational awareness.



Current System Capabilities

The platform currently supports:

✅ Multiple agricultural models

✅ Production-site workflows

✅ Automatic weather-source selection

✅ Forecast integration

✅ Data-quality auditing

✅ Observation integration

✅ Transparent model outputs

✅ Open-source deployment



Intended Users

Producers

Support crop-protection and management decisions.

Agricultural Inspectors

Support monitoring, surveillance, and extension activities.

Crop Specialists

Support evidence-based recommendations.

Government

Provide a scalable provincial agricultural decision-support framework.



Future Expansion

The platform architecture supports future additions including:



Additional pests

Additional diseases

Additional forecast products

Additional crops

Additional production regions



without redesigning the underlying framework.

