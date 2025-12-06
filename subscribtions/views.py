from django.shortcuts import render, HttpResponse
from django.http import JsonResponse
# Create your views here.
import stripe
import json
import os
from django.conf import settings
stripe.api_key = settings.STRIPE_SECRET_KEY


from rest_framework.response import Response
from rest_framework.decorators import api_view

@api_view(["POST"])
def checkout(request):
    print("POST request received!")
    try:
        checkout_session = stripe.checkout.Session.create(
            line_items=[
                {
                    # Provide the exact Price ID (for example, price_1234) of the product you want to sell
                    'price': 'price_1SbNuCPpguQphE0ULyFaZfki',
                    'quantity': 1,
                },
            ],
            mode='subscription',
            success_url= r"http://127.0.0.1:8000/api/subscribtions/success",
        )
        return Response(checkout_session.url)
    except Exception as e:
        print(e)
        error_message={
            'error': str(e)
        }
        return JsonResponse(error_message,status=400)

def success(request):
    return HttpResponse("Payment is success")

endpoint_secret = os.getenv("WEBHOOK_SECRET_KEY")
@api_view(["POST"])
def webhook(request):

  payload = request.body
  event = None

 # print("payload",payload)

  try:
    event = stripe.Event.construct_from(
      json.loads(payload), stripe.api_key
    )
  except ValueError as e:
    # Invalid payload
    return HttpResponse(status=400)

  if endpoint_secret:
        # Only verify the event if you've defined an endpoint secret
        # Otherwise, use the basic event deserialized with JSON
        sig_header = request.headers.get('stripe-signature')
        try:
            event = stripe.Webhook.construct_event(
                payload, sig_header, endpoint_secret
            )
        except stripe.error.SignatureVerificationError as e:
            print('⚠️  Webhook signature verification failed.' + str(e))
            
        print("event",event)
       
  # Handle the event
  if event.type == 'payment_intent.succeeded':
    payment_intent = event.data.object # contains a stripe.PaymentIntent
    # Then define and call a method to handle the successful payment intent.
    # handle_payment_intent_succeeded(payment_intent)
  elif event.type == 'payment_method.attached':
    payment_method = event.data.object # contains a stripe.PaymentMethod
    # Then define and call a method to handle the successful attachment of a PaymentMethod.
    # handle_payment_method_attached(payment_method)
  # ... handle other event types
  else:
    print('Unhandled event type {}'.format(event.type))

  return HttpResponse(status=200)

