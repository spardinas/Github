#!/usr/bin/python
'''
Description: Stop all ec2 instances that have tag 'autooff'='True'. 
Pre-requisites:  first create IAM Policy and execution role for Lambda function.
'''

import boto3
import logging

logger = logging.getLogger()
logger.setLevel(logging.INFO)

ec2 = boto3.resource('ec2')

def lambda_handler():
    # Use filter method to retrieve all running EC2 instances tagged as AutoOff
    filters = [{
            'Name': 'tag:autooff',
            'Values': ['True']
        },
        {
            'Name': 'instance-state-name', 
            'Values': ['running']
        }
    ]
    
    instances = ec2.instances.filter(Filters=filters)
    
    RunningInstances = [instance.id for instance in instances]
        
    if len(RunningInstances) > 0:
        shuttingDown = ec2.instances.filter(InstanceIds=RunningInstances).stop()
        print (shuttingDown)