{{/*
Expand the name of the chart.
*/}}
{{- define "docs-csc.name" -}}
{{- .Values.nameOverride | default .Chart.Name | trunc 63 | trimSuffix "-" }}
{{- end }}

{{- define "docs-csc.environment" -}}
{{ .Values.environment | default "preview" }}
{{- end }}

{{/*
Create names for resources.
*/}}
{{- define "docs-csc.origName" -}}
{{- printf "%s-original" (include "docs-csc.name" .) | trunc 63 | trimSuffix "-" }}
{{- end }}
{{- define "docs-csc.origServerName" -}}
{{- printf "%s-server" (include "docs-csc.origName" .) | trunc 63 | trimSuffix "-" }}
{{- end }}
{{- define "docs-csc.origBuilderName" -}}
{{- printf "%s-builder" (include "docs-csc.origName" .) | trunc 63 | trimSuffix "-" }}
{{- end }}
{{- define "docs-csc.s3SecretName" -}}
{{- printf "%s-s3-secret" (include "docs-csc.name" .) | trunc 63 | trimSuffix "-" }}
{{- end }}
{{- define "docs-csc.altName" -}}
{{- printf "%s-alternate" (include "docs-csc.name" .) | trunc 63 | trimSuffix "-" }}
{{- end }}
{{- define "docs-csc.altConfigName" -}}
{{- printf "%s-nginx-location" (include "docs-csc.altName" .) | trunc 63 | trimSuffix "-" }}
{{- end }}
{{- define "docs-csc.altServerName" -}}
{{- printf "%s-server" (include "docs-csc.altName" .) | trunc 63 | trimSuffix "-" }}
{{- end }}
{{- define "docs-csc.altBuilderName" -}}
{{- printf "%s-builder" (include "docs-csc.altName" .) | trunc 63 | trimSuffix "-" }}
{{- end }}
{{- define "docs-csc.altVolumeClaimName" -}}
{{- printf "%s-builds" (include "docs-csc.altName" .) | trunc 63 | trimSuffix "-" }}
{{- end }}
{{- define "docs-csc.backupsName" -}}
{{- printf "%s-backups" (include "docs-csc.name" .) | trunc 63 | trimSuffix "-" }}
{{- end }}
{{- define "docs-csc.backupsSecretName" -}}
{{- printf "%s-secret" (include "docs-csc.backupsName" .) | trunc 63 | trimSuffix "-" }}
{{- end }}
{{- define "docs-csc.backupsContainerName" -}}
{{- printf "%s-git-repo" (include "docs-csc.backupsName" .) | trunc 63 | trimSuffix "-" }}
{{- end }}
{{- define "docs-csc.probesName" -}}
{{- printf "%s-probes" (include "docs-csc.name" .) | trunc 63 | trimSuffix "-" }}
{{- end }}
{{- define "docs-csc.probesContainerName" -}}
{{- printf "%s-broken-link" (include "docs-csc.probesName" .) | trunc 63 | trimSuffix "-" }}
{{- end }}
{{- define "docs-csc.probesConfigName" -}}
{{- printf "%s-config" (include "docs-csc.probesName" .) | trunc 63 | trimSuffix "-" }}
{{- end }}

{{/*
Create chart name and version as used by the chart label.
*/}}
{{- define "docs-csc.chart" -}}
{{- printf "%s-%s" .Chart.Name .Chart.Version | replace "+" "_" | trunc 63 | trimSuffix "-" }}
{{- end }}

{{/*
Common labels
*/}}
{{- define "docs-csc.labels" -}}
helm.sh/chart: {{ include "docs-csc.chart" . }}
{{ include "docs-csc.selectorLabels" . }}
{{- if .Chart.AppVersion }}
app.kubernetes.io/version: {{ .Chart.AppVersion | quote }}
{{- end }}
app.kubernetes.io/managed-by: {{ .Release.Service }}
{{- end }}

{{/*
Component labels
*/}}
{{- define "docs-csc.componentLabels" -}}
{{- $ := index . 0 -}}
{{- $resourcename := index . 1 -}}
{{- $components := keys $.Values.components -}}
{{- $rootname := include "docs-csc.name" $ -}}
{{- $componentname := index (regexSplit "-"
                                        (trimPrefix (printf "%s-" $rootname)
                                                    $resourcename)
                                        -1)
                            0 -}}
{{- $iscomponent := keys $.Values.components | has $componentname -}}
{{- $fullname := $iscomponent | ternary (printf "%s-%s" $rootname $componentname)
                                        $rootname -}}
app.kubernetes.io/name: {{ $fullname }}
{{- if $iscomponent }}
app.kubernetes.io/component: {{ $componentname }}
{{- end }}
{{- end }}

{{/*
Selector labels
*/}}
{{- define "docs-csc.selectorLabels" -}}
app.kubernetes.io/instance: {{ .Release.Name }}
app.kubernetes.io/part-of: {{ include "docs-csc.name" . }}
{{- end }}

{{- define "docs-csc.fullImageName" -}}
{{- $ := index . 0 -}}
{{- $resourcename := index . 1 -}}
{{- $resourcename | printf "%s:latest"
                  | printf "%s/%s/%s" $.Values.localRegistry $.Release.Namespace }}
{{- end -}}

{{/*
GitBuildSource

Passed to .spec.source.git in BuildConfig [build.openshift.io/v1]
*/}}
{{- define "docs-csc.gitSource" -}}
type: Git
git:
{{ . | toYamlPretty | indent 2 }}
{{- end -}}

{{- define "docs-csc.imageBuildArg" -}}
{{- $ := first . -}}
{{- range $key := rest . }}
{{- with get ($.Values) $key }}
- name: {{ printf "%s_image" $key }}
  value: {{ printf "%s:%s@%s" .image .tag .digest | squote }}
{{- end }}
{{- end }}
{{- end -}}

{{/*
Allows for deploying forks and/or development branches.

Expects a dict of type {
  (optional) "host": <Git service hostname>
  (optional) "org": <Git organization>,
  (optional) "name": <Git repository name>,
  (optional) "branch": <Git repository branch>
}

*/}}
{{- define "docs-csc.repoOverride" -}}
{{- range $name, $value := . }}
- name: {{ printf "repo_%s" $name }}
  value: {{ $value | squote }}
{{- end }}
{{- end -}}

{{- define "docs-csc.deploymentTrigger" -}}
{{- $imagestreamname := index . 0 -}}
{{- $containername := index . 1 -}}
{{- $fieldpath := printf `spec.template.spec.containers[?(@.name=="%s")].image` $containername -}}
{{-
  dict "from" (dict "kind" "ImageStreamTag"
                           "name" ($imagestreamname | printf "%s:latest"))
       "fieldPath" $fieldpath
  | list
  | toPrettyJson
}}
{{- end -}}

{{/*
Render one Secret data entry from a value: list <Secret key> <value path> <value>.
*/}}
{{- define "docs-csc.secretEntry" -}}
{{- $key := index . 0 -}}
{{- $valuepath := index . 1 -}}
{{- $value := index . 2 -}}
{{- $value | required (printf "%s not provided!" $valuepath)
           | toString
           | b64enc
           | printf "%s: %s" $key }}
{{- end -}}
