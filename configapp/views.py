from rest_framework.views import APIView
from rest_framework.response import Response
import json
class Hello(APIView):
    def get(self,request):
        with open('oxirgijson.json','r') as f:
            data = json.loads(f.read())
            return Response(data =data)

# import json
# from rest_framework.views import APIView
# from rest_framework.response import Response
#
# class Hello(APIView):
#     def post(self, request):
#         # foydalanuvchidan kelgan ma'lumot
#         data = request.data
#
#         # json faylga yozib qo'yamiz
#         with open('oxirgijson.json', 'w') as f:
#             json.dump(data, f, indent=4)
#
#         return Response({"xabar": "Ma'lumot saqlandi", "data": data})
#
#     def get(self, request):
#         # json fayldan o‘qiymiz
#         try:
#             with open('oxirgijson.json', 'r') as f:
#                 data = json.load(f)
#         except FileNotFoundError:
#             data = {"xabar": "Hech qanday ma'lumot yo‘q. Avval POST yuboring."}
#
#         return Response(data)
#
#
#

