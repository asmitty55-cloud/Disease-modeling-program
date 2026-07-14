NL AGRICULTURAL DECISION SUPPORT PLATFORM
PROJECT HANDOFF PACKAGE
Prepared for: Future Maintainers, Supervisors, OCIO, Technical Reviewers
Project Lead: Andrew N. Smith
Role: Agriculturist II
Province: Newfoundland and Labrador

====================================================
1. PROJECT PURPOSE
====================================================

The NL Agricultural Decision Support Platform (NL Ag DSS) is a weather-driven
decision support framework designed to provide transparent, auditable and
scientifically defensible agricultural pest and disease information for
Newfoundland and Labrador.

The platform is intended to support—not replace—professional judgment.

It combines:

• Weather observations
• Production sites
• Automatic weather-station selection
• Data-quality auditing
• Forecast guidance
• Field observations
• Pest and disease models

Current operational modules:

• Cabbage Root Maggot (Delia radicum)
• Potato Late Blight

====================================================
2. CORE DESIGN PRINCIPLES
====================================================

Every component should remain:

• Transparent
• Explainable
• Auditable
• Scientifically defensible
• Expandable
• Open source

If a new feature cannot be explained clearly to a producer, inspector,
specialist or manager, it should be simplified before deployment.

====================================================
3. HIGH-LEVEL SYSTEM FLOW
====================================================

Weather Data
    ↓
Validation
    ↓
Temperature Gapfill
    ↓
Model Processing
    ↓
Forecast Integration
    ↓
API Output
    ↓
Web Application

====================================================
4. CURRENT CAPABILITIES
====================================================

DELiA RADIcUM (CABBAGE ROOT MAGGOT)

Supports:

• Spring emergence tracking
• Degree-day accumulation
• Generation timing
• Published threshold references
• Field observations
• Data quality reporting

Outputs:

• Current development stage
• Current DD accumulation
• Threshold status
• Generation timing status
• Advisory information

----------------------------------------------------

POTATO LATE BLIGHT

Supports:

Observed Conditions

• Hutton-style assessment
• Smith-style assessment
• Favourable-hour assessment
• Wetness / moisture assessment

Forecast Conditions

• HRDPS integration
• Forecast favourability
• Forecast risk periods
• High-favourability windows

Outputs:

• Risk calendar
• Forecast outlook
• High-risk periods
• Data-quality indicators

====================================================
5. AUTOMATIC WEATHER STATION SELECTION
====================================================

Production sites are not tied permanently to a station.

The platform automatically evaluates:

• Distance
• Coverage
• Eligibility
• Network status

Outputs include:

• Selected station
• Distance to station
• Candidate stations
• Selection rationale

This allows the platform to remain scalable as stations are added or removed.

====================================================
6. DATA QUALITY FRAMEWORK
====================================================

One of the platform's most important features.

Users can determine:

• Weather source
• Data coverage
• Gapfill activity
• Forecast availability
• Station-selection logic

No hidden corrections occur.

====================================================
7. TEMPERATURE GAPFILL PROTOCOL
====================================================

Purpose:

Maintain model continuity when temperature observations are missing.

Rules:

• Observed data are always preferred.
• Only temperature may be estimated.
• Every estimate is tracked.
• Missing values remain visible.

Variables allowed:

✓ Temperature

Variables never fabricated:

✗ Relative Humidity
✗ Dew Point
✗ Precipitation
✗ Leaf Wetness
✗ Disease Observations

Gapfill Priority

Observed Temperature
    ↓
Spatial Interpolation
    ↓
Historical Same-Hour Mean
    ↓
Remain Missing

All model runs report:

• Filled temperature hours
• Gapfill method count
• Remaining missing values
• Data-quality notes

====================================================
8. FORECAST FRAMEWORK
====================================================

Current forecast source:

HRDPS

Forecast outputs support:

• Risk awareness
• Operational planning
• Short-term outlooks

Forecasts do NOT provide:

• Disease confirmation
• Spray recommendations
• Economic thresholds

Forecasts supplement:

• Scouting
• Field observations
• Professional judgment

====================================================
9. FIELD OBSERVATION FRAMEWORK
====================================================

Supports:

• Pest detections
• Crop damage
• Disease observations

Observations:

• Remain traceable
• Appear alongside model outputs
• Do not overwrite model calculations

Purpose:

Provide field context and situational awareness.

====================================================
10. WEBSITE COMPONENTS
====================================================

HOMEPAGE

Purpose:

Platform introduction and model launcher.

Current status:

• Simplified
• Professional presentation
• Production-site oriented
• Map removed

----------------------------------------------------

MODEL PAGE

Purpose:

Display model outputs.

Supports:

• Site selection
• Model selection
• Data-quality reporting
• Weather-source transparency
• Forecast reporting

----------------------------------------------------

DELiA VIEW

Contains:

• DD plots
• Threshold references
• Observation markers
• Generation timing

----------------------------------------------------

BLIGHT VIEW

Contains:

• Calendar interface
• Observed conditions
• Forecast conditions
• Hutton-style indicators
• Smith-style indicators
• Moisture indicators
• Favourable-hour indicators

====================================================
11. KNOWN PROJECT STRENGTHS
====================================================

The platform is unusually strong in:

• Data provenance
• Weather transparency
• Gapfill auditing
• Explainability
• Forecast integration
• Production-site support

These capabilities are frequently absent from many agricultural DSS systems.

====================================================
12. CURRENT LIMITATIONS
====================================================

• Forecast layer remains operationally experimental.
• Only two model modules currently implemented.
• Observation database remains relatively simple.
• Limited export/reporting functions.
• Confidence reporting can be further improved.

====================================================
13. RECOMMENDED NEAR-TERM IMPROVEMENTS
====================================================

Highest-value improvements:

1. Executive summary panels

Example:

Current Risk
Forecast Risk
Recommended Action
Weather Confidence

----------------------------------------------------

2. Confidence Scoring

Examples:

High Confidence
Moderate Confidence
Low Confidence

Based on:

• Coverage
• Gapfill
• Forecast availability

----------------------------------------------------

3. Advisory PDF Export

Generate printable reports containing:

• Site
• Weather source
• Risk summary
• Forecast outlook
• Data-quality notes

----------------------------------------------------

4. Observation Database Expansion

Add:

• Photos
• Notes
• Crop
• Observer
• Location

====================================================
14. LONG-TERM EXPANSION OPTIONS
====================================================

Potential future modules:

• Swede Midge
• Onion Maggot
• Flea Beetles
• Clubroot
• Early Blight
• Colorado Potato Beetle
• Spruce budworm

The architecture was designed specifically so that new modules can be added
without redesigning the platform.

====================================================
15. CHANGE MANAGEMENT POLICY
====================================================

Before deployment:

1. Create backup.
2. Commit working version.
3. Verify Delia outputs.
4. Verify Blight outputs.
5. Verify forecast outputs.
6. Verify API responses.

Deploy only features that remain:

• Scientifically Defensible
• Explainable
• Auditable

If one of those conditions fails, the feature should not be released.

====================================================
16. TECHNICAL STARTUP
====================================================

Create environment

python -m venv venv

Activate

Windows:
venv\Scripts\activate

Linux:
source venv/bin/activate

Install dependencies

pip install -r requirements.txt

Run application

python app.py

Open

http://127.0.0.1:5000

====================================================
17. EXECUTIVE SUMMARY
====================================================

The NL Agricultural Decision Support Platform is an open-source,
weather-driven provincial framework designed to support agricultural
decision-making in Newfoundland and Labrador.

The platform combines:

• Weather observations
• Forecast guidance
• Data-quality auditing
• Automatic weather-source selection
• Field observations
• Scientific pest and disease models

to provide transparent, explainable and defensible decision support.

Current operational modules include:

• Cabbage Root Maggot (Delia radicum)
• Potato Late Blight

The platform provides a scalable foundation for future agricultural
decision-support capabilities across Newfoundland and Labrador.