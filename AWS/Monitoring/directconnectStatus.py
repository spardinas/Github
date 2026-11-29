#!/usr/bin/python
'''
usage: directConnectStatus.py [-h] -d <directconnectid>

Description: Monitors an AWS Direct Connect Gateway

optional arguments:
  -h, --help            show this help message and exit
  -d <directconnectid>, --directconnect <directconnectid>
                        Direct Connect ID to monitor

'''

import argparse
import boto3

def get_parameters(args):

  client = boto3.client('directconnect')
  response = client.describe_direct_connect_gateways(
    directConnectGatewayId=args.directconnect
  )
  for dxgw in response['directConnectGateways']:
    if dxgw['directConnectGatewayState'] == 'available':
      print("OK")
    else:
      print("KO")

def main():
  parser = argparse.ArgumentParser(description="Description: Monitors DX status")
  parser.add_argument('-d', '--directconnect', help="Direct Connect ID to monitor", required=True)
  args = parser.parse_args()

  get_parameters(args)

if __name__ == "__main__":
  main()