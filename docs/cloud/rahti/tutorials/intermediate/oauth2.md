!!! warning "Middle level"
    A knowledge of Kubernetes environment and how webservers work is required. It is also useful to know how authentication works. This tutorial uses OKD CLI tool [oc](../../get-started/cli.md)

# How to deploy OAuth2 Proxy in Rahti

!!! note Quickstart
    This tutorial is part of the [Rahti Quick Starts](../../get-started/web-interface.md#quick-starts). You can find it [here](https://console.rahti.csc.fi/quickstart?quickstart=qs-oauth2-proxy)

We will explain how to deploy and use [OAuth2 Proxy](https://oauth2-proxy.github.io/oauth2-proxy/) to provide authentication control
using Providers such as Google, GitHub, and others.

In this tutorial, we will see how to use GitHub

!!! warning
    This is a simple proof of concept. Naturally, your application should be able to control the access based on groups, email, username, ...

## Deploy your web application

First, we will deploy a very simple web application, this [flask demo](https://github.com/CSCfi/rahti-flask-hello). Follow the instructions
from the GitHub repo.

Don't create the Route, it won't be necessary because we will use `Oauth2` as a reverse proxy.

## Create your GitHub OAuth Apps

You need to go to [GitHub](https://github.com/settings/developers) > OAuth Apps

Click on New OAuth App

![New GitHub OAuth App](../../../img/GitHub-new-oauth-app.png)

Fill in the different fields:

- **Application Name**: Give a name to your GitHub OAuth Application
- **Homepage URL**: The homepage of your web application. In this example, you will use the route `https://demo-oauth2.rahtiapp.fi`
- **Redirect URI**: Your applications's callback URL. In this example, it will be like `https://demo-oauth2.rahtiapp.fi/oauth2/callback`

## Deploy OAuth2 Proxy

To deploy [OAuth2 Proxy](https://oauth2-proxy.github.io/oauth2-proxy/), we will use a .yaml file. Create a new file named `oauth2.yaml` and copy this:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    k8s-app: oauth2-proxy
  name: oauth2-proxy
spec:
  replicas: 1
  selector:
    matchLabels:
      k8s-app: oauth2-proxy
  template:
    metadata:
      labels:
        k8s-app: oauth2-proxy
    spec:
      containers:
      - args:
        - --provider=github
        - --client-id=<CLIENT_ID_FROM_GITHUB>
        - --client-secret=<CLIENT_SECRET_FROM_GITHUB>
        - --redirect-url=https://demo-oauth2.rahtiapp.fi/oauth2/callback
        - --email-domain=*
        - --reverse-proxy=true
        - --upstream=http://rahti-flask-hello.<YOUR_CSC_PROJECT_NAME>.svc.cluster.local:8080/
        - --http-address=0.0.0.0:4180
        - --set-authorization-header=true
        - --set-xauthrequest=true
        - --pass-access-token=true
        - --cookie-secure=true
        - --cookie-secret=<YOUR_COOKIE_SECRET>
        image: quay.io/oauth2-proxy/oauth2-proxy:latest
        imagePullPolicy: Always
        name: oauth2-proxy
        ports:
        - containerPort: 4180
          protocol: TCP
        resources: {}

---

apiVersion: v1
kind: Service
metadata:
  labels:
    k8s-app: oauth2-proxy
  name: oauth2-proxy
spec:
  ports:
  - name: http
    port: 4180
    protocol: TCP
    targetPort: 4180
  selector:
    k8s-app: oauth2-proxy

---

apiVersion: route.openshift.io/v1
kind: Route
metadata:
  name: demo-oauth2
spec:
  host: demo-oauth2.rahtiapp.fi
  to:
    kind: Service
    name: oauth2-proxy
    weight: 100
  port:
    targetPort: http
  tls:
    termination: edge
    insecureEdgeTerminationPolicy: Redirect

```

The most important things are:

- `--provider=github`
- `--client-id=` Copy from the GitHub OAuth Apps created previously
- `--client-secret=` Copy from the GitHub OAuth Apps created previously
- `--cookie-secret=` You can generate one by running this command: `openssl rand -base64 16`
- `--upstream=` Replace `<YOUR_CSC_PROJECT_NAME>` by the name of your Rahti project

Once done, apply the configuration:

```sh
oc apply -f oauth2.yaml
```

## Test

Now that we have:

1. Our web application
2. Our GitHub OAuth App
3. OAuth2 proxy deployed and acting as reverse proxy

Here is schema:

![OAuth2 schema](../../../img/oauth2.png)

Try to access to https://demo-oauth2.rahtiapp.fi

You should see the OAuth2 Proxy Homepage and a **Sign in with GitHub** button.

![oauth2 proxy homepage](../../../img/oauth2-proxy-homepage.png)

Proceed

Once you have validated your credentials and let GitHub access your data, you should be redirected to the web application:

![Flask homepage](../../../img/flask-demo-homepage.png)

# Few comments

Congrats! You managed to deploy an OAuth2 Proxy to access your website.

This example use the local service name `rahti-flask-hello.<YOUR_CSC_PROJECT_NAME>.svc.cluster.local` of the Python Flask app in the Oauth2 yaml file. To make redirection work using the local service name, both apps (OAuth2 and the Python Flask app) must be deployed in the same Rahti project (namespace).

If you want to have the two containers in the same pod, you can take a look at the advanced tutorial about [sidecars](../advanced/sidecar-proxy-authentication.md)

Keep in mind that this example doesn't control the name, username or email. A good application must be able to check the email for example and
let the user access the applications or not.

Here is an example of OAuth2 Proxy + Kubernetes-Dashboard: <https://kubernetes.github.io/ingress-nginx/examples/auth/oauth-external-auth/#example-oauth2-proxy-kubernetes-dashboard>

In this example, it is possible to give access to the cluster by controlling the email of the user with [kubernetes RBAC](https://kubernetes.io/docs/reference/access-authn-authz/rbac/)
