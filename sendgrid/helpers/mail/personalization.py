class Personalization(object):
    """A Personalization defines who should receive an individual message and
    how that message should be handled.
    """

    def __init__(self):
        """Create an empty Personalization and initialize member variables."""
        self._tos = []
        self._from_email = None
        self._ccs = []
        self._bccs = []
        self._subject = None
        self._headers = []
        self._substitutions = []
        self._custom_args = []
        self._send_at = None
        self._dynamic_template_data = None

    def add_email(self, email):
        pass
    
    def _get_unique_recipients(self, recipients):
        pass


    @property
    def tos(self):
        """A list of recipients for this Personalization.

        :rtype: list(dict)
        """
        pass

    @tos.setter
    def tos(self, value):
        pass

    def add_to(self, email):
        """Add a single recipient to this Personalization.

        :type email: Email
        """
        pass

    @property
    def from_email(self):
        pass

    @from_email.setter
    def from_email(self, value):
        pass

    def set_from(self, email):
        pass

    @property
    def ccs(self):
        """A list of recipients who will receive copies of this email.

        :rtype: list(dict)
        """
        pass

    @ccs.setter
    def ccs(self, value):
        pass

    def add_cc(self, email):
        """Add a single recipient to receive a copy of this email.

        :param email: new recipient to be CCed
        :type email: Email
        """
        pass

    @property
    def bccs(self):
        """A list of recipients who will receive blind carbon copies of this email.

        :rtype: list(dict)
        """
        pass

    @bccs.setter
    def bccs(self, value):
        pass

    def add_bcc(self, email):
        """Add a single recipient to receive a blind carbon copy of this email.

        :param email: new recipient to be BCCed
        :type email: Email
        """
        pass

    @property
    def subject(self):
        """The subject of your email (within this Personalization).

        Char length requirements, according to the RFC:
        https://stackoverflow.com/a/1592310

        :rtype: string
        """
        pass

    @subject.setter
    def subject(self, value):
        pass

    @property
    def headers(self):
        """The headers for emails in this Personalization.

        :rtype: list(dict)
        """
        pass

    @headers.setter
    def headers(self, value):
        pass

    def add_header(self, header):
        """Add a single Header to this Personalization.

        :type header: Header
        """
        pass

    @property
    def substitutions(self):
        """Substitutions to be applied within this Personalization.

        :rtype: list(dict)
        """
        pass

    @substitutions.setter
    def substitutions(self, value):
        pass

    def add_substitution(self, substitution):
        """Add a new Substitution to this Personalization.

        :type substitution: Substitution
        """
        pass

    @property
    def custom_args(self):
        """The CustomArgs that will be carried along with this Personalization.

        :rtype: list(dict)
        """
        pass

    @custom_args.setter
    def custom_args(self, value):
        pass

    def add_custom_arg(self, custom_arg):
        """Add a CustomArg to this Personalization.

        :type custom_arg: CustomArg
        """
        pass

    @property
    def send_at(self):
        """A unix timestamp allowing you to specify when you want emails from
        this Personalization to be delivered. Scheduling more than 72 hours in
        advance is forbidden.

        :rtype: int
        """
        pass

    @send_at.setter
    def send_at(self, value):
        pass

    @property
    def dynamic_template_data(self):
        """Data for dynamic transactional template.
        Should be JSON-serializable structure.

        :rtype: JSON-serializable structure
        """
        pass

    @dynamic_template_data.setter
    def dynamic_template_data(self, value):
        pass

    def get(self):
        """
        Get a JSON-ready representation of this Personalization.

        :returns: This Personalization, ready for use in a request body.
        :rtype: dict
        """
        personalization = {}

        for key in ['tos', 'ccs', 'bccs']:
            value = getattr(self, key)
            if value:
                personalization[key[:-1]] = value

        from_value = getattr(self, 'from_email')
        if from_value:
            personalization['from'] = from_value

        for key in ['subject', 'send_at', 'dynamic_template_data']:
            value = getattr(self, key)
            if value:
                personalization[key] = value

        for prop_name in ['headers', 'substitutions', 'custom_args']:
            prop = getattr(self, prop_name)
            if prop:
                obj = {}
                for key in prop:
                    obj.update(key)
                    personalization[prop_name] = obj

        return personalization
