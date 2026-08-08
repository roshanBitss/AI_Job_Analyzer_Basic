class JDLoder:
    def __init__(self, jd_text):
        self.jd_text = jd_text
    def load_jd(self,jd_text):
        """ Clean and prepare the job description text.
            Args:
                jd_text (str): Raw job description text.
            Returns:
                str: Cleaned job description text.
        """
        if not jd_text:
            raise ValueError("Job description text is required.")
        jd_text = jd_text.strip()
        return jd_text
        


        