# Phase 8 Measurement Protocol

## Title

Measurement and extraction protocol for liquid crystal lens evidence.

## Contents

This protocol has two tracks:

- literature extraction for report-ready evidence
- laboratory or partner measurement when physical samples become available

No figure, table, or claim should enter `./report.html` unless the source, method, unit, and limitation are recorded.

## Literature Extraction Protocol

### Source Selection

Use this priority order:

1. peer-reviewed papers and conference PDFs with methods and measured values
2. patents for architecture, claim scope, assignee, and IP risk, not for product performance
3. official filings and standards pages for corporate, regulatory, and standards facts
4. company pages and press releases for product claims only
5. trade press, newspapers, analyst posts, and market reports only as leads or corroboration

### Extraction Steps

1. Record source ID, reference number, title, URL, access date, and local snapshot path.
2. Identify device route: refractive LC lens, Fresnel LC lens, modal LC lens, PB/geometric-phase LC lens, blue-phase LC lens, LC metasurface, LC dimming/light-valve device, or comparator.
3. Extract only values with units and measurement context.
4. Record the exact figure, table, equation, paragraph, or page reference.
5. Record method, instrument, wavelength, polarization, temperature, sample size, and uncertainty if available.
6. Mark missing method details as `quality_flag=needs_fulltext` or `quality_flag=abstract_only`.
7. If two sources conflict, do not average them; create separate rows and mark the contradiction.

### Required Metrics

Every route comparison should attempt to collect:

- aperture or clear aperture
- focal length and optical power range
- response time, rise/fall time, or switching time
- drive voltage and frequency
- wavelength and polarization condition
- transmittance, haze, efficiency, or diffraction efficiency
- wavefront error, MTF, imaging quality, or spot size
- operating temperature and environmental conditions
- sample count, repeatability, and reliability if reported
- package thickness, weight, or stack complexity where relevant

## Laboratory Measurement Protocol

### Sample Identification

Each physical sample must receive a stable `sample_id` before testing.

Required sample metadata:

- supplier or fabrication batch
- device route
- intended application
- active aperture
- cell gap or stack description if known
- LC material if disclosed
- electrode design if disclosed
- driver board and firmware version
- handling restrictions

### Environmental Conditions

Record before each test:

- room temperature in degC
- relative humidity
- time since power-on
- optical wavelength or spectrum
- polarization state
- drive voltage waveform and frequency
- sample orientation

### Calibration

Before measurement:

- calibrate or record calibration status for wavefront sensor/interferometer
- check photodiode/oscilloscope timing response
- check spectrometer/haze/transmittance setup baseline
- record camera lens, target, and distance for MTF/image tests
- record environmental chamber calibration date for reliability tests

### Optical Performance Tests

#### Wavefront And Optical Power

- Measure zero-voltage state and at least five voltage/frequency setpoints.
- Record wavefront map, fitted optical power in diopters, residual wavefront error, and usable aperture.
- Repeat at least three times per setpoint after returning to zero state.
- Report mean, standard deviation, and any hysteresis.

#### Response Time

- Use photodiode, camera, or wavefront time-series method appropriate to the device.
- Record rise time and fall time separately.
- Define threshold convention, such as 10-90 percent or 90-10 percent.
- Repeat at least 10 cycles per setpoint.

#### Haze, Transmittance, And Efficiency

- Record wavelength or spectrum.
- Measure baseline substrate/reference and powered states.
- Record haze, transmittance, and diffraction efficiency if relevant.
- Note polarization dependence.

#### Imaging Quality

- Use USAF target, slanted-edge MTF, point spread function, or customer-relevant target.
- Record camera, lens, distance, illumination, wavelength, and processing script.
- Store raw images under `./data/raw/measurements/`.

### Reliability Screens

Minimum first-pass screens:

- 24-hour powered hold at target drive condition
- 10-cycle temperature test across expected operating range
- humidity exposure if eyewear or outdoor use is claimed
- cleaning/handling screen for any eyewear route
- connector flex or handling test for packaged module

Record failures as rows, not as comments hidden in notebooks.

## Quality Gates

A metric row is `ready_for_report` only when:

- source or sample ID is present
- unit is present
- method is present
- limitation is present
- uncertainty or sample size is present, or the absence is explicitly marked
- license status allows citation or internally generated charting

If a row fails any gate, set `quality_flag` to one of:

- `needs_fulltext`
- `abstract_only`
- `estimated`
- `blocked`
- `contradiction`
- `needs_repeat`
- `license_blocked`

## File Outputs

- Raw source snapshots: `./data/raw/source_texts/`
- Raw measurements: `./data/raw/measurements/`
- Raw collection manifest: `./data/raw/collection_manifest.tsv`
- Technical extraction table: `./data/processed/phase8_metric_extraction_template.tsv`
- Media/license register: `./data/metadata/phase8_media_license_register.tsv`
- Future analysis scripts: `./analysis/scripts/`
