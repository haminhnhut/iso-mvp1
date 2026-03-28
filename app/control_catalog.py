from __future__ import annotations

from app.models import ControlDefinition


def load_controls() -> list[ControlDefinition]:
    return [
        ControlDefinition(
            control_id="A.5.9",
            title="Asset Inventory",
            description="Maintain an inventory of information and associated assets.",
            keywords=["asset inventory", "inventory", "device inventory", "system inventory"],
            questionnaire_key="asset_inventory",
            safeguards=[
                "Maintain a central asset register for systems, laptops, repos, and critical SaaS tools.",
                "Assign ownership to each asset and review quarterly.",
            ],
            criticality="medium",
        ),
        ControlDefinition(
            control_id="A.5.19",
            title="Supplier Security Review",
            description="Review and manage information security risks from suppliers.",
            keywords=["vendor review", "supplier review", "third party risk", "security questionnaire"],
            questionnaire_key="vendor_reviews",
            safeguards=[
                "Maintain a supplier risk review process for critical vendors.",
                "Store SOC 2 or ISO evidence for high-risk suppliers.",
            ],
            criticality="medium",
        ),
        ControlDefinition(
            control_id="A.5.24",
            title="Incident Response Planning",
            description="Plan and prepare for information security incidents.",
            keywords=["incident response", "security incident", "playbook", "incident plan"],
            questionnaire_key="incident_plan",
            safeguards=[
                "Document an incident response plan with owners and severity levels.",
                "Run tabletop exercises at least annually.",
            ],
            criticality="high",
        ),
        ControlDefinition(
            control_id="A.5.30",
            title="ICT Readiness for Business Continuity",
            description="Prepare information and systems for continuity and recovery.",
            keywords=["backup", "restore", "disaster recovery", "business continuity"],
            questionnaire_key="encrypted_backups",
            safeguards=[
                "Document backup scope, retention, restore testing, and ownership.",
                "Encrypt backups and test restoration regularly.",
            ],
            criticality="high",
        ),
        ControlDefinition(
            control_id="A.6.3",
            title="Security Awareness and Training",
            description="Ensure staff receive appropriate security awareness and training.",
            keywords=["security training", "awareness training", "phishing training", "training record"],
            safeguards=[
                "Run annual security awareness training for all employees.",
                "Track completion evidence and overdue reminders.",
            ],
            criticality="medium",
        ),
        ControlDefinition(
            control_id="A.6.5",
            title="Responsibilities After Termination",
            description="Define and enforce offboarding responsibilities.",
            keywords=["offboarding", "termination", "deprovision", "access removed"],
            questionnaire_key="offboarding_24h",
            safeguards=[
                "Enforce deprovisioning within 24 hours of termination.",
                "Track offboarding tickets and access removal timestamps.",
            ],
            criticality="high",
        ),
        ControlDefinition(
            control_id="A.8.2",
            title="Privileged Access Rights",
            description="Allocate and control privileged access rights.",
            keywords=["admin access", "privileged access", "super admin", "least privilege"],
            questionnaire_key="mfa_admin",
            safeguards=[
                "Review privileged access at least quarterly.",
                "Require approvals and justification for elevated access.",
            ],
            criticality="high",
        ),
        ControlDefinition(
            control_id="A.8.5",
            title="Secure Authentication",
            description="Use secure authentication mechanisms such as MFA.",
            keywords=["mfa", "multi-factor", "sso", "authentication"],
            questionnaire_key="mfa_admin",
            safeguards=[
                "Require MFA for all admins and remote access accounts.",
                "Standardize SSO where possible.",
            ],
            criticality="high",
        ),
        ControlDefinition(
            control_id="A.8.15",
            title="Logging",
            description="Produce, protect, and review logs.",
            keywords=["logging", "audit log", "security log", "siem", "monitoring"],
            questionnaire_key="logging_monitoring",
            safeguards=[
                "Enable logs for authentication, admin activity, and sensitive actions.",
                "Retain logs according to policy and review anomalies.",
            ],
            criticality="high",
        ),
        ControlDefinition(
            control_id="A.8.16",
            title="Monitoring Activities",
            description="Monitor networks, systems, and applications for unusual behavior.",
            keywords=["monitoring", "alert", "detection", "anomaly", "security monitoring"],
            questionnaire_key="logging_monitoring",
            safeguards=[
                "Configure alerting for suspicious authentication and privileged changes.",
                "Document ownership for security monitoring review.",
            ],
            criticality="high",
        ),
        ControlDefinition(
            control_id="A.8.8",
            title="Management of Technical Vulnerabilities",
            description="Identify and address technical vulnerabilities promptly.",
            keywords=["vulnerability", "scanner", "scan report", "dependency scan", "patch"],
            questionnaire_key="vulnerability_scanning",
            safeguards=[
                "Run recurring vulnerability scanning for code and infrastructure.",
                "Track remediation timelines based on severity.",
            ],
            criticality="high",
        ),
        ControlDefinition(
            control_id="A.8.25",
            title="Secure Development Lifecycle",
            description="Apply security throughout development and change management.",
            keywords=["pull request", "code review", "ci/cd", "branch protection", "secure development"],
            questionnaire_key="secure_pr_reviews",
            safeguards=[
                "Require code review and branch protection for production repos.",
                "Add secret scanning and dependency checks to CI/CD.",
            ],
            criticality="high",
        ),
        ControlDefinition(
            control_id="A.5.18",
            title="Access Rights Review",
            description="Review access rights at planned intervals.",
            keywords=["access review", "quarterly review", "permission review", "rbac review"],
            questionnaire_key="access_review",
            safeguards=[
                "Run quarterly access reviews for critical systems.",
                "Keep reviewer sign-off evidence for each review cycle.",
            ],
            criticality="medium",
        ),
    ]
