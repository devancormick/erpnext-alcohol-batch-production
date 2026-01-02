# ERPNext Alcohol Batch Production System

A mobile-first ERPNext solution for batch/lot-based production tracking, container-based handling, and comprehensive inventory management in the alcohol manufacturing industry.

## Features

### Core Functionality
- **Batch & Lot Traceability**: End-to-end tracking from input to final product
- **Container-Based Workflows**: Support for numbered totes and mixing tanks
- **Multi-Stage Production**: Processing → Mixing → Bottling workflows
- **Automatic Loss Calculation**: System-calculated losses at each stage
- **Inventory Reconciliation**: System vs physical inventory comparison
- **CSV Sales Import**: Import sales data without API integrations

### Production Stages
1. **Processing Stage**: Input intake, batch creation, tote assignment
2. **Mixing/Blending Stage**: Multi-tank support, ABV calculations, dilution calculations
3. **Bottling/Packaging Stage**: Official measurement point, package/SKU assignment

### Automation & Validation
- ABV calculation from density + temperature
- Automatic alcohol-content calculations
- Automatic dilution calculations
- Hard-stop validations preventing invalid data entry
- Monthly process loss validation

### Mobile-First Design
- Extremely simple, phone-friendly UI
- Large buttons and minimal required fields
- Plain language (no ERP jargon)
- Custom pages for floor staff
- Responsive design for iOS & Android browsers

## Technology Stack

- **Platform**: ERPNext (Frappe Framework)
- **Frontend**: Frappe UI (mobile-responsive)
- **Backend**: Python (Frappe Framework)
- **Database**: MariaDB/MySQL
- **Reporting**: Jinja2 templates, PDF/Excel export

## Project Structure

```
erpnext-alcohol-batch-production/
├── README.md
├── .gitignore
├── apps/                    # ERPNext apps
│   └── alcohol_batch/      # Custom app for alcohol batch production
├── config/                  # Configuration files
├── docs/                    # Documentation
└── tests/                   # Test files
```

## Installation

### Prerequisites
- ERPNext installed and configured
- Python 3.8+
- MariaDB/MySQL
- Node.js and npm

### Setup Steps

1. Clone the repository:
```bash
git clone <repository-url>
cd erpnext-alcohol-batch-production
```

2. Install ERPNext custom app:
```bash
bench get-app alcohol_batch
bench install-app alcohol_batch
```

3. Configure the system:
- Set up company and warehouses
- Configure batch numbering series
- Set up user roles and permissions

## Usage

### For Floor Staff
- Access custom production pages via mobile browser
- Use large buttons for common operations
- Follow simplified workflows without ERPNext training

### For Administrators
- Configure products and SKUs
- Set up tanks and totes
- Generate reports and reconcile inventory
- Import sales data via CSV

## Reporting

The system generates:
- Input/intake logs
- Production logs (with start & end time)
- Mixing/blending logs
- Daily bottling logs
- Loss summaries (by batch and stage)
- Inventory reports (system vs physical)
- Sales summaries by internal SKU

## Development

### Custom Doctypes
- Tote Master
- Tank Master
- Processing Work Order
- Mixing Work Order
- Bottling Work Order
- Sales Import

### Key Customizations
- Custom scripts for ABV calculations
- Automatic loss calculation logic
- Validation rules and hard-stops
- Mobile-first custom pages
- Custom reports and exports

## Contributing

This is a private project. Please contact the project maintainer for contribution guidelines.

## License

Private - All rights reserved
