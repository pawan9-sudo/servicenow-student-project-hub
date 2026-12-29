"""Design challenges addressed by each project's code, and screens to capture.

Each entry: ([(challenge, cause, solution), ...], (configuration, script, security))
"""

CHALLENGES = {
    "01": ([
        ("Mandatory fields can be bypassed through imports or the REST API", "UI Policies run only in the browser", "A before Business Rule checks the resolution code and notes on the server"),
        ("The VIP warning does not appear", "`IncidentUtilsAjax` is not client callable, or the test user is not marked VIP", "Tick Client callable on the Script Include and set VIP on the test user"),
        ("An old VIP warning could stay after changing the caller", "Field messages remain on the form", "The client script clears the previous message before each check"),
    ], ("UI Policy that makes resolution fields mandatory", "Resolution validation Business Rule", "Incident list seen by a user without the `itil` role")),
    "02": ([
        ("No rule is found for a valid category", "The rule stores a label such as Hardware, but the script compares the choice value `hardware`", "Store the exact choice value in `u_category` and tick `u_active`"),
        ("Incidents go to an unexpected group", "Native assignment rules or a second flow also assign incidents", "Disable overlapping rules while testing and use only one assignment method"),
        ("An existing assignment could be overwritten", "The rule could run on every new incident", "The Business Rule runs only when the assignment group is empty"),
    ], ("`u_assignment_rule` list with sample rules", "`AssignmentEngine` Script Include", "ACLs on `u_assignment_rule`")),
    "03": ([
        ("Repeated escalations for the same SLA", "The scheduled job runs every 15 minutes", "A log row in `u_sla_escalation_log` makes later runs skip that SLA"),
        ("No escalation is raised", "The assignment group has no manager", "Set a manager on the assignment group and check the system log"),
        ("Testing takes hours", "The P1 SLA lasts 4 hours", "Use a 10-minute test SLA and run the job with Execute Now"),
    ], ("P1 Resolution SLA definition", "Escalation scheduled job", "ACLs on `u_sla_escalation_log`")),
    "04": ([
        ("No tasks are created", "The template type differs from the request type, or the template is inactive", "Use the same `u_type` values in both tables and activate the templates"),
        ("Tasks are created twice", "The flow and the insert Business Rule are both active", "Deactivate the insert Business Rule when using the flow"),
        ("A request could close with open tasks", "Nothing links the request state to its tasks by default", "A before Business Rule blocks closing while any child task is active"),
    ], ("Lifecycle template records", "`LifecycleTasks` Script Include", "ACLs for the `u_hr_lifecycle` role")),
    "05": ([
        ("The approval flow does not start", "The flow is inactive or not selected on the catalog item", "Activate the flow and select it in the catalog item's process settings"),
        ("The manager approval has no approver", "The requester has no manager on their user record", "Set a manager for the test requester"),
        ("The justification check never triggers", "Variable names or choice values differ from the script", "Name the variables `access_level` and `justification` and use the value `admin`"),
    ], ("Application Access catalog item and variables", "Approval flow in Flow Designer", "Self-approval Business Rule")),
    "06": ([
        ("Invalid quantities could reach the server", "The client script runs only in the browser", "A before Business Rule on `sc_req_item` enforces the same 1 to 5 limit"),
        ("The developer option stays hidden", "The laptop choice value does not match the UI Policy condition", "Use `laptop` as the choice value and check the Catalog UI Policy action"),
        ("The quantity check does not run", "The variable name differs from `qty`", "Name the variable exactly `qty`"),
    ], ("Hardware Request catalog form", "Quantity validation client script", "User Criteria on the catalog item")),
    "07": ([
        ("A high-risk change is not blocked", "The Authorize state value differs, or the check runs before scoring", "Confirm the state value and keep scoring at order 100 and the check at order 200"),
        ("Scores are higher than expected during testing", "An earlier unsuccessful change exists on the same CI", "Test with a CI that has no failed changes"),
        ("Users could edit the score", "Custom fields are editable by default", "Restrict write access to the score fields with a field-level ACL"),
    ], ("Change form showing risk score and reasons", "`ChangeRiskCalculator` Script Include", "Field-level ACL on `u_risk_score`")),
    "08": ([
        ("No matches appear", "`DuplicateIncidentAjax` is not client callable", "Tick Client callable and create `DuplicateMatcher` first"),
        ("Demo incidents are not matched", "Only active incidents from the last 7 days are checked", "Create fresh test incidents"),
        ("Common words inflate similarity", "Words such as the and with appear in many tickets", "The matcher ignores a list of common words"),
    ], ("List of similar test incidents", "`DuplicateMatcher` Script Include", "`DuplicateIncidentAjax` using GlideRecordSecure")),
    "09": ([
        ("The dependant list is empty", "Parent and child are reversed in the relationship", "Create the relationship so the parent depends on the child"),
        ("A circular relationship could loop forever", "Two CIs depend on each other", "The script tracks visited CIs and stops at three levels"),
        ("The test script prints CI not found", "The CI name differs from `demo-db-01`", "Replace the name in the test script with your CI's name"),
    ], ("CI relationship list or Dependency View", "`CIImpact` Script Include", "Native CMDB role or ACL")),
    "10": ([
        ("A hardware asset cannot be created", "No hardware model or model category exists", "Create the model category and model first"),
        ("The owner check does not run", "The condition does not match the In use state", "Set the condition to `install_status = 1`"),
        ("No warranty event appears", "The event is not registered or the asset has no assignee", "Register `asset.warranty.expiring` and assign the test asset"),
    ], ("Hardware asset record", "Warranty scheduled job", "ACLs on `u_software_entitlement`")),
    "11": ([
        ("The API returns 403", "The integration user cannot create incidents", "Give the user `u_integration` and the minimum access needed to create incidents"),
        ("Retries could create duplicate incidents", "Monitoring tools resend requests", "The API looks up `correlation_id` and returns the existing incident"),
        ("Outbound calls fail", "The REST Message or method name differs from the script", "Name them exactly `Partner API` and `post_update`"),
    ], ("Scripted REST API resource", "`PartnerClient` Script Include", "REST API ACL requiring `u_integration`")),
    "12": ([
        ("Re-importing creates duplicates", "Coalesce is off on the serial number map", "Set Coalesce to true on the `serial_number` field map"),
        ("Every row is ignored", "Staging column names differ from the script", "Match the columns to `u_name` and `u_serial_number`"),
        ("The owner is empty", "No user has that email address", "Create the test user or correct the email"),
    ], ("Transform Map with field maps", "onBefore transform script", "Import access for `import_admin`")),
    "13": ([
        ("ACLs cannot be created", "The `security_admin` role is not elevated", "Elevate the role from the user menu"),
        ("Everything is visible while testing", "Testing as admin bypasses restrictions", "Impersonate the test users"),
        ("Users see other people's cases", "A broader ACL still grants access", "Remove or narrow the broader ACL on the table"),
    ], ("`u_conf_case` table definition", "ACL script for reading cases", "List of ACLs on `u_conf_case`")),
    "14": ([
        ("Saving fails with Select a severity", "Severity choice values are not lowercase", "Use `critical`, `high`, `medium` and `low`"),
        ("The assignment group stays empty", "The CI has no support group", "Set Support group on the test CIs"),
        ("Overdue items could be escalated daily", "The job runs every day", "The `u_escalated` flag limits escalation to once"),
    ], ("`u_vuln_finding` form", "Due date and group Business Rule", "ACLs for `u_vuln_analyst`")),
    "15": ([
        ("`DuplicateMatcher` is undefined", "The helper Script Include is missing", "Create `DuplicateMatcher` before `ResolutionAssistant`"),
        ("No suggestions appear", "There are no resolved incidents with notes or published articles with similar wording", "Add resolved test incidents and publish a related article"),
        ("The Suggest resolution button is missing", "Form button is unticked or the user lacks `itil`", "Tick Form button and test as an `itil` user"),
    ], ("Resolved test incidents and knowledge articles", "`ResolutionAssistant` Script Include", "UI Action condition `gs.hasRole('itil')`")),
}
