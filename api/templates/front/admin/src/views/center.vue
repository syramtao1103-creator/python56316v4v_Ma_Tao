<template>
	<div :style='{"padding":"0 20px 20px","margin":"0px 0px 0 0","borderRadius":"0","background":"none"}'>
		<el-form
			:style='{"border":"0px solid #ddd","padding":"30px","boxShadow":"none","borderRadius":"10px","flexWrap":"wrap","background":"#ffffff","display":"flex"}'
			class="add-update-preview"
			ref="ruleForm"
			:model="ruleForm"
			label-width="150px"
		>
				<el-form-item :style='{"width":"calc(50% - 40px)","margin":"0 0px 20px 0","display":"flex"}'   v-if="flag=='yonghu'"  label="UserAccount" prop="yonghuzhanghao">
					<el-input v-model="ruleForm.yonghuzhanghao" :readonly="ro.yonghuzhanghao" placeholder="UserAccount" clearable></el-input>
				</el-form-item>
				<el-form-item :style='{"width":"calc(50% - 40px)","margin":"0 0px 20px 0","display":"flex"}'   v-if="flag=='yonghu'"  label="User Name" prop="yonghuxingming">
					<el-input v-model="ruleForm.yonghuxingming" :readonly="ro.yonghuxingming" placeholder="User Name" clearable></el-input>
				</el-form-item>
				<el-form-item :style='{"width":"calc(50% - 40px)","margin":"0 0px 20px 0","display":"flex"}' v-if="flag=='yonghu'" label="Profile Photo" prop="touxiang">
					<file-upload
						tip="Click to upload your avatar"
						action="file/upload"
						:limit="1"
						:multiple="false"
						:fileUrls="ruleForm.touxiang?ruleForm.touxiang:''"
						@change="yonghutouxiangUploadChange"
					></file-upload>
				</el-form-item>
				<el-form-item :style='{"width":"calc(50% - 40px)","margin":"0 0px 20px 0","display":"flex"}' v-if="flag=='yonghu'"  label="Gender" prop="xingbie">
					<el-select filterable v-model="ruleForm.xingbie" :disabled="ro.xingbie" placeholder="Please select your gender">
						<el-option
							v-for="(item,index) in yonghuxingbieOptions"
							v-bind:key="index"
							:label="item"
							:value="item">
						</el-option>
					</el-select>
				</el-form-item>
				<el-form-item :style='{"width":"calc(50% - 40px)","margin":"0 0px 20px 0","display":"flex"}'   v-if="flag=='yonghu'"  label="Contact Information" prop="lianxifangshi">
					<el-input v-model="ruleForm.lianxifangshi" :readonly="ro.lianxifangshi" placeholder="Contact Information" clearable></el-input>
				</el-form-item>
				<el-form-item :style='{"width":"calc(50% - 40px)","margin":"0 0px 20px 0","display":"flex"}' v-if="flag=='users'" label="User Name" prop="username">
					<el-input v-model="ruleForm.username" placeholder="User Name"></el-input>
				</el-form-item>
				<el-form-item :style='{"width":"calc(50% - 40px)","margin":"0 0px 20px 0","display":"flex"}' v-if="flag=='users'" label="Profile Photo" prop="image">
					<file-upload
						tip="Click to upload your avatar"
						action="file/upload"
						:limit="1"
						:multiple="false"
						:fileUrls="ruleForm.image?ruleForm.image:''"
						@change="usersimageUploadChange"
					></file-upload>
				</el-form-item>
				<el-form-item :style='{"width":"1005px","padding":"0","flexWrap":"wrap","justifyContent":"center","display":"flex"}'>
					<el-button class="btn3" type="primary" @click="onUpdateHandler">
						<span class="icon iconfont icon-queren15"></span>
						submit
					</el-button>
				</el-form-item>
		</el-form>
	</div>
</template>
<script>
// 校验引入
	import { 
		isNumber,
		isIntNumer,
		isMobile,
	} from "@/utils/validate";

	export default {
		data() {
			return {
				ruleForm: {},
				flag: '',
				usersFlag: false,
				yonghuxingbieOptions: [],
			};
		},
		mounted() {
			var table = this.$storage.get("sessionTable");
			this.flag = table;
			this.$http({
				url: `${this.$storage.get("sessionTable")}/session`,
				method: "get"
			}).then(({ data }) => {
				if (data && data.code === 0) {
					if(table == 'yonghu') {
						this.ro = {
							yonghuzhanghao: false,
							mima: false,
							yonghuxingming: false,
							touxiang: false,
							xingbie: false,
							lianxifangshi: false,
							money: false,
							status: false,
							passwordwrongnum: false,
						}
					}

					this.ruleForm = data.data;
				} else {
					this.$message.error(data.msg);
				}
			});
			this.yonghuxingbieOptions = "male,female".split(',')
		},
		methods: {
			yonghutouxiangUploadChange(fileUrls) {
				this.ruleForm.touxiang = fileUrls;
			},
			usersimageUploadChange(fileUrls) {
				this.ruleForm.image = fileUrls;
			},
			onUpdateHandler() {
				if(this.ruleForm.yonghuzhanghao && ((this.ruleForm.yonghuzhanghao).toString().length<3) && `yonghu` == this.flag){
					this.$message.error(`UserAccount长度不能小于3`);
					return
				}
				if(this.ruleForm.yonghuzhanghao && ((this.ruleForm.yonghuzhanghao).toString().length>10) && `yonghu` == this.flag){
					this.$message.error(`UserAccount长度不能大于10`);
					return
				}
				if((!this.ruleForm.mima)&& 'yonghu'==this.flag){
					this.$message.error('password can not be empty');
					return
				}
				if(this.ruleForm.touxiang!=null) {
					this.ruleForm.touxiang = this.ruleForm.touxiang.replace(new RegExp(this.$base.url,"g"),"");
				}
				if('yonghu' ==this.flag && this.ruleForm.lianxifangshi&&(!isMobile(this.ruleForm.lianxifangshi))){
					this.$message.error(`Contact information must be provided in mobile phone number format`);
					return
				}
				if('yonghu' ==this.flag && this.ruleForm.money&&(!isNumber(this.ruleForm.money))){
					this.$message.error(`The balance should be entered as a numerical value`);
					return
				}
				if('yonghu' ==this.flag && this.ruleForm.status&&(!isIntNumer(this.ruleForm.status))){
					this.$message.error(`The status should be an integer`);
					return
				}
				if('yonghu' ==this.flag && this.ruleForm.passwordwrongnum&&(!isIntNumer(this.ruleForm.passwordwrongnum))){
					this.$message.error(`The number of incorrect password attempts should be an integer`);
					return
				}
				if('users'==this.flag && this.ruleForm.username.trim().length<1) {
					this.$message.error(`User Name can not be empty`);
					return	
				}
				if(this.flag=='users'){
					this.ruleForm.image = this.ruleForm.image.replace(new RegExp(this.$base.url,"g"),"")
				}
				this.$http({
					url: `${this.$storage.get("sessionTable")}/update`,
					method: "post",
					data: this.ruleForm
				}).then(({ data }) => {
					if (data && data.code === 0) {
						if(this.flag=='users'){
							this.$storage.set('headportrait',this.ruleForm.image)
						}else {
							if(this.flag == 'yonghu') {
								this.$storage.set('headportrait',this.ruleForm.touxiang)
							}
						}
						this.$message({
							message: "Modify信息成功",
							type: "success",
							duration: 1500,
							onClose: () => {
								window.location.reload();
							}
						});
					} else {
						this.$message.error(data.msg);
					}
				});
			},
		}
	};
</script>
<style lang="scss" scoped>
	.el-date-editor.el-input {
		width: auto;
	}
	
	.add-update-preview .el-form-item /deep/ .el-form-item__label {
				padding: 0 10px;
				color: #333333;
				white-space: nowrap;
				font-weight: 500;
				width: 150px;
				font-size: 16px;
				line-height: 64px;
				text-align: left;
				height: 64px;
			}
	
	.add-update-preview .el-form-item /deep/ .el-form-item__content {
		margin-left: auto !important;
		margin: auto !important;
		flex: 1;
		display: flex;
		width: 100%;
		justify-content: flex-start;
		align-items: flex-start;
		flex-wrap: wrap;
	}
	
	.add-update-preview .el-input /deep/ .el-input__inner {
				border-radius: 4px;
				padding: 0 0 0 30px;
				box-shadow: inset 0px 3px 6px 1px rgba(0,0,0,0.16);
				outline: none;
				color: #333;
				background: #fafafa;
				width: 100%;
				font-size: 16px;
				border-color: #DADFE6;
				border-width: 1px;
				border-style: solid;
				height: 64px;
			}
	
	.add-update-preview .el-select /deep/ .el-input__inner {
				border-radius: 4px;
				padding: 0 0 0 30px;
				box-shadow: inset 0px 3px 6px 1px rgba(0,0,0,0.16);
				outline: none;
				color: #333;
				background: #fafafa;
				width: 100%;
				font-size: 16px;
				border-color: #DADFE6;
				border-width: 1px;
				border-style: solid;
				height: 64px;
			}
	
	.add-update-preview .el-date-editor /deep/ .el-input__inner {
				border-radius: 4px;
				padding: 0 0 0 30px;
				box-shadow: inset 0px 3px 6px 1px rgba(0,0,0,0.16);
				outline: none;
				color: #333;
				background: #fafafa;
				width: 100%;
				font-size: 16px;
				border-color: #DADFE6;
				border-width: 1px;
				border-style: solid;
				height: 64px;
			}
	
	.add-update-preview /deep/ .el-upload--picture-card {
		background: transparent;
		border: 0;
		border-radius: 0;
		width: auto;
		height: auto;
		line-height: initial;
		vertical-align: middle;
	}
	
	.add-update-preview /deep/ .el-upload-list .el-upload-list__item {
				border: 1px solid #e8e9eb;
				cursor: pointer;
				border-radius: 4px;
				color: #999;
				background: #fafafa;
				font-weight: 600;
				width: 80px;
				font-size: 30px;
				line-height: 80px;
				text-align: center;
				height: 80px;
			}
	
	.add-update-preview /deep/ .el-upload .el-icon-plus {
				border: 1px solid #e8e9eb;
				cursor: pointer;
				border-radius: 4px;
				color: #999;
				background: #fafafa;
				font-weight: 600;
				width: 80px;
				font-size: 30px;
				line-height: 80px;
				text-align: center;
				height: 80px;
			}
	
	.add-update-preview .el-textarea /deep/ .el-textarea__inner {
				border-radius: 4px;
				padding: 12px 12px 12px 20px;
				box-shadow: inset 0px 3px 6px 1px rgba(0,0,0,0.16);
				outline: none;
				color: #666;
				background: #fafafa;
				width: 100%;
				font-size: 16px;
				border-color: #e8e9eb;
				border-width: 1px;
				border-style: solid;
				height: auto;
			}
	
	.add-update-preview .btn3 {
				cursor: pointer;
				padding: 0 24px;
				margin: 4px;
				color: #FFFFFF;
				font-weight: bold;
				font-size: 16px;
				border-radius: 24px;
				outline: none;
				background: #0CB906;
				width: 176px;
				border-width: 0;
				min-width: 154px;
				height: 47px;
				.iconfont {
						margin: 0 2px;
						color: #fff;
						display: none;
						font-size: 16px;
						height: 40px;
					}
	}
	
	.add-update-preview .btn3:hover {
				opacity: 0.8;
			}
	.editor>.avatar-uploader {
		line-height: 0;
		height: 0;
	}
</style>
