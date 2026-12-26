"""API description of this add-on, read by ta_core."""
ADDON = "TA-qnap_nas_for_splunk"
ROOT = "ta_qnap_nas_for_splunk"
STREAMS = {'qnap_nas_s3': {'sourcetype': 'qnap:nas',
                 's3_endpoint': '',
                 'spec': {'handler': 's3', 'format': 'text', 'time': ''}}}
