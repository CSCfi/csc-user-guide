{{- define "networking.rahtiappHost" -}}
{{- printf "%s.rahtiapp.fi" (include "docs-csc.name" .) }}
{{- end -}}

{{- define "networking.siteHost" -}}
{{- .Values.site.host | default (include "networking.rahtiappHost" .) }}
{{- end -}}

{{- define "networking.sitePath" -}}
{{- $ := index . 0 -}}
{{- $path := index . 1 -}}
{{ dict "scheme" "https"
                 "host" (include "networking.siteHost" $)
                 "path" $path
   | urlJoin
   | squote }}
{{- end -}}

{{- define "networking.ingressName" -}}
{{- .Values.site.host | required "site.host not provided!"
                      | replace "." "-"
                      | trunc 63
                      | trimSuffix "-" }}
{{- end -}}

{{- define "networking.domainTlsSecretName" -}}
{{- printf "%s-tls" (include "networking.ingressName" .) | trunc 63 | trimSuffix "-" }}
{{- end -}}

{{- define "networking.webHookSecretName" -}}
{{- printf "%s-webhook" (include "docs-csc.origName" .) | trunc 63 | trimSuffix "-" }}
{{- end -}}

{{- define "networking.acmeIssuerName" -}}
{{- .Values.site.acme.issuerName
    | required "site.acme.issuerName not provided!"
    | printf "%s-acme-%s" (include "docs-csc.name" .)
    | trunc 63
    | trimSuffix "-" -}}
{{- end -}}

{{- define "networking.acmeEabSecretName" -}}
{{- printf "%s-eab-hmac" (include "networking.acmeIssuerName" . ) | trunc 63 | trimSuffix "-" -}}
{{- end -}}

{{- define "networking.acmeAccountKeySecretName" -}}
{{- printf "%s-account-key" (include "networking.acmeIssuerName" .) | trunc 63 | trimSuffix "-" -}}
{{- end -}}

{{- define "networking.ipAllowlistAnnotation" -}}
{{- with .Values.site.ipAllowlist }}
{{ join " " . | printf "haproxy.router.openshift.io/ip_allowlist: %q" }}
{{- end }}
{{- end -}}

{{- define "networking.ingressMetadata" -}}
{{- $ := index . 0 -}}
{{- $ingressname := index . 1 -}}
name: {{ $ingressname }}
labels:
{{ include "docs-csc.labels" $ | indent 2 }}
{{ include "docs-csc.name" $ | list $ | include "docs-csc.componentLabels" | indent 2 }}
annotations:
  haproxy.router.openshift.io/redirect-to-https: 'true'
{{- with include "networking.ipAllowlistAnnotation" $ | trim }}{{ nindent 2 . }}{{ end }}
{{- end }}
